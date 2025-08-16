from pathlib import Path

from nonebot_plugin_htmlrender import template_to_pic

from .models import ParatranzProjectModel, ParatranzUserModel, ParatranzUserProjectModel


class Renderer:
    @staticmethod
    async def render_project_info(project: ParatranzProjectModel) -> bytes:
        project.desc = project.desc.replace("\n", "<br/>")
        if "http" not in project.logo:
            project.logo = f"https://paratranz.cn{project.logo}!logo"
        return await template_to_pic(
            template_path=(Path(__file__).parent / "templates").__str__(),
            template_name="project_info.jinja2",
            templates={"project": project},
            pages={
                "viewport": {"width": 1024, "height": 768},
                "base_url": f"file://{(Path(__file__).parent / 'templates')}"
            }
        )

    @staticmethod
    async def render_user_info(user: ParatranzUserModel, user_projects: list[ParatranzUserProjectModel]) -> bytes:
        for idx, user_project in enumerate(user_projects):
            if "http" not in user_project.project.logo:
                user_projects[idx].project.logo = f"https://paratranz.cn{user_project.project.logo}!logo"
        return await template_to_pic(
            template_path=(Path(__file__).parent / "templates").__str__(),
            template_name="user_info.jinja2",
            templates={"user": user, "user_projects": user_projects},
            pages={
                "viewport": {"width": 768, "height": 1024},
                "base_url": f"file://{(Path(__file__).parent / 'templates')}"
            }
        )


__all__ = [
    "Renderer"
]
