# Connect Radio Studio to ChatGPT

Use a personal or tightly restricted workspace. This private stdio server trusts the users of the connected tunnel. Anyone with access to its tools can start rendering and use the host's resources. It has no separate user login. Keep the tunnel private.

1. In https://platform.openai.com/settings/organization/tunnels create a tunnel named Radio Studio. Associate your target ChatGPT workspace and the Platform organization providing its runtime credentials. Workspace and organization permissions apply.
2. Install the official tunnel-client on PATH first. Open a private terminal and run

       cd /path/to/radio-studio
       bash connect.sh

   Enter the tunnel ID and then the runtime key when prompted. Use a restricted tunnel runtime key from https://platform.openai.com/settings/organization/api-keys . Never paste a key in chat or use an admin key here. The launcher keeps the key in process memory and uses an environment reference in the profile. Keep the client running. Stopping it or suspending the host interrupts access.
3. Open https://chatgpt.com/plugins and select + → Add custom MCP server. Name it Radio Studio. Suggested description is “Write sourced stories, plan shots and render supported educational videos.” Select Tunnel and the matching tunnel ID. The stdio server uses no additional OAuth. Review access and the four tools, then create and install the plugin.
4. In a fresh chat select Radio Studio and ask “Write the age-five water cycle story for children, then show the shot plan and existing film.” For a new video try “Render the standard age-five addition lesson.”

The tools are studio_guide, write_story, direct_story and render_lesson. ChatGPT authors new stories using the guide. Rendering is limited to the bundled lesson topics. The water-cycle tool returns the existing film. Custom production and arbitrary file editing remain in the local studio.

For continuous service move the unpacked bundle to an always-on trusted Linux host in a path without spaces. Run bash install.sh --lessons and install the official tunnel-client from https://github.com/openai/tunnel-client/releases/latest on PATH. Run .venv/bin/python radio_test.py to test. Serve node serve.cjs behind an authenticated private HTTPS proxy and put the full viewer base URL ending in /studio/ in .studio-url. Without that setting media paths are relative. Start bash connect.sh from the bundle. Do not expose the viewer's local port publicly. Keep the tunnel runtime credential in a private secret store.

Official instructions
https://developers.openai.com/plugins/deploy/connect-chatgpt
https://developers.openai.com/api/docs/guides/secure-mcp-tunnels
