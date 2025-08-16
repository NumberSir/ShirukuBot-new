from urllib.parse import quote

import httpx
from nonebot import get_plugin_config

from .config import Config
from .models import (
    ParatranzProjectModel,
    ParatranzProjectFilterModel,
    ParatranzUserModel, ParatranzUserFilterModel, ParatranzUserProjectModel
)

config = get_plugin_config(Config)


class ParatranzApi:
    def __init__(self, client: httpx.AsyncClient = httpx.AsyncClient()):
        self._client = client
        self._headers = {"Authorization": f"Bearer {config.paratranz_token}"}

        self._base_url = "https://paratranz.cn/api"

    async def get_project(self, project_id: int) -> ParatranzProjectModel:
        """获取项目信息"""
        url = f"{self.base_url}/projects/{project_id}"
        response = await self.client.get(url, headers=self.headers)
        return ParatranzProjectModel.model_validate(response.json())

    async def search_project(self, keyword: str) -> ParatranzProjectFilterModel:
        """根据项目名查询项目信息"""
        url = f"{self.base_url}/projects"
        params = {"filter": quote(keyword)}
        response = await self.client.get(url, headers=self.headers, params=params)
        return ParatranzProjectFilterModel.model_validate(response.json())

    async def get_user(self, user_id: int) -> ParatranzUserModel:
        """获取用户信息"""
        url = f"{self.base_url}/users/{user_id}"
        response = await self.client.get(url, headers=self.headers)
        return ParatranzUserModel.model_validate(response.json())

    async def search_user(self, keyword: str) -> ParatranzUserFilterModel:
        """根据用户名查询用户信息"""
        url = f"{self.base_url}/users"
        params = {"keyword": quote(keyword)}
        response = await self.client.get(url, headers=self.headers, params=params)
        return ParatranzUserFilterModel.model_validate(response.json())

    async def get_user_projects(self, user_id: int) -> list[ParatranzUserProjectModel]:
        """获取用户加入的项目信息"""
        url = f"{self.base_url}/users/{user_id}/projects"
        response = await self.client.get(url, headers=self.headers)
        return [ParatranzUserProjectModel.model_validate(_) for _ in response.json()]

    @property
    def client(self) -> httpx.AsyncClient:
        return self._client

    @property
    def headers(self) -> dict:
        return self._headers

    @property
    def base_url(self) -> str:
        return self._base_url


__all__ = [
    "ParatranzApi",
]
