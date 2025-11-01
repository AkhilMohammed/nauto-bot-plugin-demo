from nautobot.apps.ui import NavbarMenuItem, NavbarMenu, NavbarMenuGroup

menu_items = (
    NavbarMenu(name="Demo", groups=(
        NavbarMenuGroup(
            name="Demo Plugin Group",
            items=(
                NavbarMenuItem(
                    link="plugins:nautobot_demo_plugin:demo_view",
                    name="Demo Page"
                ),
            ),
        ),
    )),
)
