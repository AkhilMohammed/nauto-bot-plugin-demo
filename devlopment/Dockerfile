FROM ghcr.io/nautobot/nautobot:2.2

WORKDIR /opt/nautobot

# Copy plugin code
COPY nautobot_demo_plugin /opt/nautobot/plugins/nautobot_demo_plugin

# Copy plugin config
COPY nautobot_config.py /opt/nautobot/nautobot_config.py

# Install plugin-specific requirements if needed
COPY plugin_requirements.txt /tmp/plugin_requirements.txt
RUN pip install --no-cache-dir -r /tmp/plugin_requirements.txt || true

CMD ["nautobot-server", "start"]
