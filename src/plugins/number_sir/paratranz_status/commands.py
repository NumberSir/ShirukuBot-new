from nonebot_plugin_alconna import (
    At,
    Args,
    Subcommand,
    Option,
    Field, )


subcommand_project = Subcommand(
    "project",
    # 查询信息
    Subcommand(
        "info",
        Args["project?#项目ID/项目昵称", int | str, Field(completion=lambda: "请输入要查询的项目ID/项目昵称")]["project_id?#项目ID", int, Field(completion=lambda: "请输入想要查询项目的id")],
        alias=["查询", "进度", "信息", "-i"],
        help_text="查询Paratranz项目信息",
    ),
    # 绑定查询昵称
    Subcommand(
        "bind",
        Option("-i|--id|id|项目id", Args["project_id#项目ID", int, Field(completion=lambda: "请输入要绑定的项目ID")], help_text="要绑定的项目ID"),
        Option("-n|--name|name|项目名|名称", Args["project_name#项目名", str, Field(completion=lambda: "请输入要绑定的项目昵称")], help_text="要绑定的项目查询昵称"),
        alias=["绑定", "-b"],
        help_text="为要查询的Paratranz项目ID绑定一个昵称",
    ),
    alias=["项目", "-p"],
    help_text="Paratranz项目相关功能",
)

subcommand_user = Subcommand(
    "user",
    # 查询信息
    Subcommand(
        "info",
        Args["user?#用户ID/用户名", int | str, Field(completion=lambda: "请输入要查询的用户ID/用户名")],
        alias=["查询", "信息", "-i"],
        help_text="查询Paratranz用户信息",
    ),
    # 查询贡献
    Subcommand(
        "contribute",
        Option("-u|--user|user|用户", Args["user?#用户ID/用户名", int | str, Field(completion=lambda: "请输入要查询的用户ID/用户名")], help_text="要查询的用户ID/用户名"),
        Option("-p|--project|project|项目", Args["project?#项目ID/项目昵称", int | str, Field(completion=lambda: "请输入要查询的项目ID/项目昵称")], help_text="要查询的项目ID/项目昵称"),
        alias=["贡献", "-c"],
        help_text="查询Paratranz用户对项目的贡献",
    ),
    # 绑定 QQ 号
    Subcommand(
        "bind",
        Option("-u|--user|user|用户", Args["user?#用户ID/用户名", int | str, Field(completion=lambda: "请输入要绑定的用户ID/用户名")], help_text="要绑定的Paratranz用户ID/用户名"),
        Option("-q|--qq|qq|qq号", Args["qq?#qq号", At | int, Field(completion=lambda: "请输入要绑定的QQ号/@用户")], help_text="要绑定的qq号/@qq用户"),
        alias=["绑定", "-b"],
        help_text="为Paratranz用户绑定一个QQ用户",
    ),
    alias=["用户", "-u"],
    help_text="Paratranz用户相关功能",
)