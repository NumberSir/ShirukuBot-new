from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class ParatranzProjectFilterModel(BaseModel, extra="allow"):
    page: int | None = Field(default=None)
    pageSize: int | None = Field(default=None)
    rowCount: int | None = Field(default=None)
    results: list["ParatranzProjectModel"] | None = Field(default_factory=list)


class ParatranzProjectModel(BaseModel, extra="allow"):
    id: int | None = Field(default=None, description="项目ID")
    logo: str | None = Field(default=None, description="项目LOGO链接")
    name: str | None = Field(default=None, description="项目名称")
    privacy: int | None = Field(default=None, description="项目隐私状态 * 0 - 公开 * 1 - 内部（项目公开但动态及文件私密） * 2 - 私密")
    stage: int | None = Field(default=None, description="项目状态")
    createdAt: datetime | None = Field(default=None, description="项目创建时间")
    updatedAt: datetime | None = Field(default=None, description="项目修改时间")
    uid: int | None = Field(default=None, description="所有者用户ID")
    desc: str | None = Field(default=None, description="项目说明")
    source: str | None = Field(default=None, description="源语言")
    dest: str | None = Field(default=None, description="目标语言")
    members: int | None = Field(default=None, description="成员数量")
    game: str | None = Field(default=None, description="所属游戏")
    license: str | None = Field(default=None, description="项目使用的许可证")
    abuse: int | None = Field(default=None, description="未知")
    activeLevel: float | None = Field(default=None, description="项目活跃度")
    rank: int | None = Field(default=None, description="未知")
    download: int | None = Field(default=None, description="下载权限 * 0 - 公开 * 1 - 内部 * 2 - 私密")
    joinMode: int | None = Field(default=None, description="加入方式 * 0 - 公开（所有用户都可以直接加入项目） * 1 - 申请（加入项目需提交申请） * 2 - 测试（加入项目需完成测试） * 3 - 私密（仅管理员可添加成员）")
    issueMode: int | None = Field(default=None, description="讨论权限 * 0 - 公开（所有用户都可以创建及加入讨论） * 1 - 内部（仅项目成员可以创建讨论但所有用户都可以加入） * 2 - 私密（仅项目成员可以创建及加入讨论）")
    reviewMode: int | None = Field(default=None, description="校对等级 * 0 - 无须校对 * 1 - 一次校对 * 2 - 二次校对")
    extra: Optional["ParatranzProjectExtraModel"] = Field(default=None)
    owner: Optional["ParatranzUserModel"] = Field(default=None)
    stats: Optional["ParatranzProjectStatsModel"] = Field(default=None)
    relatedGames: list[str] | None = Field(default_factory=list)
    isPrivate: bool | None = Field(default=None)
    gameName: str | None = Field(default=None)
    formats: Optional["ParatranzProjectFormatsModel"] = Field(default=None)
    webhook: Optional["ParatranzProjectWebhookModel"] = Field(default=None)
    termsCount: int | None = Field(default=None)
    filesCount: int | None = Field(default=None)
    issuesCount: int | None = Field(default=None)
    announcementsCount: int | None = Field(default=None)
    applicationsCount: int | None = Field(default=None)
    tasksCount: int | None = Field(default=None)
    tagRules: list["ParatranzProjectTagRuleModel"] | None = Field(default_factory=list)


class ParatranzProjectExtraModel(BaseModel, extra="allow"):
    link: str | None = Field(default=None)
    isMod: bool | None = Field(default=None)
    credit: str | None = Field(default=None)
    version: str | None = Field(default=None)
    compatible: str | None = Field(default=None)
    creditLink: str | None = Field(default=None)
    hasTranslation: bool | None = Field(default=None)

    json_: bool | None = Field(default=None, alias="json")
    chars: bool | None = Field(default=None)
    task: bool | None = Field(default=None)
    titles: list[str] | None = Field(default_factory=list)
    ymlHeader: bool | None = Field(default=None)
    autoTrim: bool | None = Field(default=None)
    modVersion: str | None = Field(default=None)
    ymlFilename: bool | None = Field(default=None)
    customTests: bool | None = Field(default=None)
    publishLink: str | None = Field(default=None)
    disaleBatchSave: bool | None = Field(default=None)
    enableNewLuaParser: bool | None = Field(default=None)


class ParatranzProjectStatsModel(BaseModel, extra="allow"):
    id: int | None = Field(default=None)
    deletedAt: datetime | None = Field(default=None)
    rank: int | None = Field(default=None)
    modifiedAt: datetime | None = Field(default=None)
    total: int | None = Field(default=None)
    translated: int | None = Field(default=None)
    disputed: int | None = Field(default=None)
    checked: int | None = Field(default=None)
    reviewed: int | None = Field(default=None)
    hidden: int | None = Field(default=None)
    locked: int | None = Field(default=None)
    words: int | None = Field(default=None)
    members: int | None = Field(default=None)
    tp: float | str | None = Field(default=None)
    cp: float | str | None = Field(default=None)
    rp: float | str | None = Field(default=None)


class ParatranzProjectFormatsModel(BaseModel, extra="allow"):
    csv: str | None = Field(default=None)
    json_: str | None = Field(default=None, alias="json")
    txt: str | None = Field(default=None)
    po: str | None = Field(default=None)
    pot: str | None = Field(default=None)

    yml: str | None = Field(default=None)

    ini: str | None = Field(default=None)
    tmx: str | None = Field(default=None)
    mqxliff: str | None = Field(default=None)


class ParatranzProjectWebhookModel(BaseModel, extra="allow"):
    discord: str | None = Field(default=None)


class ParatranzProjectTagRuleModel(BaseModel, extra="allow"):
    type: int | None = Field(default=None)
    source: str | None = Field(default=None)
    string: str | None = Field(default=None)
    predefined: bool | None = Field(default=None)


class ParatranzUserFilterModel(BaseModel, extra="allow"):
    page: int | None = Field(default=None)
    pageCount: int | None = Field(default=None)
    pageSize: int | None = Field(default=None)
    rowCount: int | None = Field(default=None)
    results: list["ParatranzUserModel"] | None = Field(default_factory=list)


class ParatranzUserModel(BaseModel, extra="allow"):
    id: int | None = Field(default=None, description="用户ID")
    createdAt: datetime | None = Field(default=None, description="用户创建时间")
    updatedAt: datetime | None = Field(default=None, description="用户修改时间")
    lastVisit: datetime | None = Field(default=None, description="用户最近访问时间")
    username: str | None = Field(default=None, description="用户名", examples=["bruceczk"])
    nickname: str | None = Field(default=None, description="用户昵称", examples=["机智的布鲁斯"])
    bio: str | None = Field(default=None, description="用户简介", examples=["是站长"])
    avatar: str | None = Field(default=None, description="用户头像", examples=[])
    email: str | None = Field(default=None, description="用户邮箱", examples=[])
    github: int | None = Field(default=None, description="", examples=[])
    role: int | None = Field(default=None, description="", examples=[])
    credit: int | None = Field(default=None, description="用户信用值，低于0将会被限制使用", examples=[])
    translated: int | None = Field(default=None, description="用户翻译的词条数量", examples=[])
    reviewed: int | None = Field(default=None, description="用户审核的词条数量", examples=[])
    commented: int | None = Field(default=None, description="用户发布的评论数", examples=[])
    edited: int | None = Field(default=None, description="用户编辑的词条数量", examples=[])
    points: float | None = Field(default=None, description="用户的贡献值（PP），计算公式为 1 * 翻译词条总词数 + 0.5 * 编辑词条总词数 + 0.2 * 审核词条总词数", examples=[])
    deletedAt: datetime | None = Field(default=None, description="用户删除时间", examples=[])
    abusesCount: int | None = Field(default=None, description="", examples=[])
    isOnline: bool | None = Field(default=None, description="用户当前是否在线", examples=[])


class ParatranzUserProjectModel(BaseModel, extra="allow"):
    createdAt: datetime | None = Field(default=None)
    game: str | None = Field(default=None)
    id: int | None = Field(default=None)
    permission: int | None = Field(default=None)
    privacy: int | None = Field(default=None)
    uid: int | None = Field(default=None)
    project: Optional["ParatranzProjectModel"] = Field(default=None)


__all__ = [
    "ParatranzProjectFilterModel",
    "ParatranzUserFilterModel",

    "ParatranzProjectModel",
    "ParatranzProjectExtraModel",
    "ParatranzProjectStatsModel",
    "ParatranzUserModel",
    "ParatranzUserProjectModel",
]
