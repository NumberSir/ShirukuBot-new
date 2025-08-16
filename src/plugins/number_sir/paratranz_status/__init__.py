from nonebot import get_plugin_config, require, get_driver
from nonebot.plugin import PluginMetadata

require("nonebot_plugin_datastore")
require("nonebot_plugin_alconna")
from nonebot_plugin_alconna import (
    on_alconna,
    At,
    Match,
    Alconna,
    CommandMeta,
    UniMessage,
)

from .commands import subcommand_project, subcommand_user
from .config import Config
from .data_source import ParatranzApi
from .render import Renderer

config = get_plugin_config(Config)
global_config = get_driver().config


__plugin_meta__ = PluginMetadata(
    name="Paratranz 项目/用户相关信息查询",
    description="查询 Paratranz 平台上指定项目/用户的信息",
    usage=f"{list(global_config.command_start)[0] if global_config.command_start else ''}paratranz --help",
    type="application",
    homepage="",
    config=Config,
    extra={},
)


paratranz = on_alconna(
    Alconna(
        # 主命令头
        "paratranz",
        subcommand_project,
        # 用户相关
        subcommand_user,
        meta=CommandMeta(
            description=__plugin_meta__.description,
            usage=__plugin_meta__.usage,
            example=f"{list(global_config.command_start)[0] if global_config.command_start else ''}paratranz --help"
        ),
    ),
    use_cmd_start=True,
    skip_for_unmatch=False,
    comp_config={"lite": True},
)


paratranz.shortcut("pt查询", {"command": "paratranz project info", "fuzzy": True, "prefix": True})
paratranz.shortcut("pt进度", {"command": "paratranz project info", "fuzzy": True, "prefix": True})
paratranz.shortcut("pt信息", {"command": "paratranz project info", "fuzzy": True, "prefix": True})
paratranz.shortcut("pt项目信息", {"command": "paratranz project info", "fuzzy": True, "prefix": True})
paratranz.shortcut("pt项目绑定", {"command": "paratranz project bind -i {%0} -n {%1}", "fuzzy": True, "prefix": True})

paratranz.shortcut("pt用户信息", {"command": "paratranz user info", "fuzzy": True, "prefix": True})
paratranz.shortcut("pt贡献", {"command": "paratranz user contribute -u {%0} -p {%1}", "fuzzy": True, "prefix": True})
paratranz.shortcut("pt用户贡献", {"command": "paratranz user contribute -u {%0} -p {%1}", "fuzzy": True, "prefix": True})
paratranz.shortcut("pt用户绑定", {"command": "paratranz user bind -u {%0} -q {%1}", "fuzzy": True, "prefix": True})


@paratranz.assign("project.info")
async def _(project: Match[int | str]):
    if not project.available:
        return

    if isinstance(project.result, int) or (isinstance(project.result, str) and project.result.isnumeric()):
        project_data = await ParatranzApi().get_project(project.result)
        project_image = await Renderer.render_project_info(project_data)
        await paratranz.send(UniMessage.image(raw=project_image))
    elif isinstance(project.result, str):
        search_results = await ParatranzApi().search_project(project.result)
        if search_results.results:
            length = len(search_results.results)
            if length == 1:
                project_data = await ParatranzApi().get_project(search_results.results[0].id)
                project_image = await Renderer.render_project_info(project_data)
                await paratranz.send(UniMessage.image(raw=project_image))
            elif length < 5:
                await paratranz.send(f"共查询到 {length} 个相关项目，分别为：")
                await paratranz.send(''.join(f"\n- {result.name} #{result.id}" for result in search_results.results))
            else:
                await paratranz.send(f"共查询到 {length} 个相关项目，前 5 个分别为：")
                await paratranz.send(''.join(f"\n- {result.name} #{result.id}" for result in search_results.results[:5]))
        else:
            await paratranz.send(f"未查询到与“{project.result}”相关的项目！")


@paratranz.assign("project.bind")
async def _(project_id: Match[int], project_name: Match[str]):
    await paratranz.send(f"paratranz project bind -i <{project_id.result=} ({type(project_id.result)=})> -n <{project_name.result=} ({type(project_name.result)=})>")


@paratranz.assign("user.info")
async def _(user: Match[int | str]):
    if not user.available:
        return

    if isinstance(user.result, int) or (isinstance(user.result, str) and user.result.isnumeric()):
        user_data = await ParatranzApi().get_user(user.result)
        user_projects = await ParatranzApi().get_user_projects(user.result)
        user_image = await Renderer.render_user_info(user_data, user_projects)
        await paratranz.send(UniMessage.image(raw=user_image))
    elif isinstance(user.result, str):
        search_results = await ParatranzApi().search_user(user.result)
        if search_results.results:
            length = len(search_results.results)
            if length == 1:
                user_data = await ParatranzApi().get_user(search_results.results[0].id)
                user_projects = await ParatranzApi().get_user_projects(search_results.results[0].id)
                user_image = await Renderer.render_user_info(user_data, user_projects)
                await paratranz.send(UniMessage.image(raw=user_image))
            elif length < 5:
                await paratranz.send(f"共查询到 {length} 名相关用户，分别为：")
                await paratranz.send(''.join(f"\n- {result.nickname or result.username} #{result.id}" for result in search_results.results))
            else:
                await paratranz.send(f"共查询到 {length} 名相关用户，前 5 名分别为：")
                await paratranz.send(''.join(f"\n- {result.nickname or result.username} #{result.id}" for result in search_results.results[:5]))
        else:
            await paratranz.send(f"未查询到与“{user.result}”相关的用户！")


@paratranz.assign("user.contribute")
async def _(user: Match[int | str], project: Match[int | str]):
    await paratranz.send(f"paratranz user contribute -u <{user.result} ({type(user.result)=})> -p <{project.result=} ({type(project.result)=})>")


@paratranz.assign("user.bind")
async def _(user: Match[int | str], qq: Match[int | At]):
    await paratranz.send(f"paratranz user bind -u <{user.result=} ({type(user.result)=})> -q <{qq.result=} ({type(qq.result)=})>")
