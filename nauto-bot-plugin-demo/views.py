from django.shortcuts import render
from nautobot.core.views import generic

class DemoView(generic.ObjectListView):
    queryset = []
    template_name = "nautobot_demo_plugin/demo.html"
