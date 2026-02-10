import gradio
import socket

from facefusion import state_manager, logger
from facefusion.uis.components import output, output_options, instant_runner, source, target, terminal


def pre_check() -> bool:
	return True


def render() -> gradio.Blocks:
	with gradio.Blocks() as layout:
		# Header
		with gradio.Row():
			with gradio.Column():
				gradio.Markdown('# AI FACE SWAPPER')

		with gradio.Row():
			with gradio.Column(scale = 6):
				with gradio.Blocks():
					source.render()
				with gradio.Blocks():
					target.render()
			with gradio.Column(scale = 6):
				with gradio.Blocks():
					terminal.render()
				with gradio.Blocks():
					output.render()
				with gradio.Blocks():
					output_options.render()
				with gradio.Blocks():
					instant_runner.render()
	return layout


def listen() -> None:
	source.listen()
	target.listen()
	terminal.listen()
	output.listen()
	output_options.listen()
	instant_runner.listen()
def run(ui : gradio.Blocks) -> None:
	# respect CLI or config provided host/port values
	host = state_manager.get_item('server_name') or '0.0.0.0'
	port = state_manager.get_item('server_port') or 7860

	# Compute friendly URLs to show to the user. Gradio may print 0.0.0.0
	# which is a bind address and not usable in a browser. Provide both
	# a localhost URL and a LAN URL derived from the machine's IP.
	try:
		sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
		# connect to an external address to determine the outbound interface
		sock.connect(('8.8.8.8', 80))
		lan_ip = sock.getsockname()[0]
		sock.close()
	except Exception:
		lan_ip = '0.0.0.0'

	# Use the configured host (usually 0.0.0.0) for the Local URL so it's clear the
	# server is bound to all interfaces. Use the detected LAN IP for the WLAN URL.
	local_url = f'http://{host}:{port}'
	lan_url = f'http://{lan_ip}:{port}'

	# Print clean, user-friendly URLs BEFORE launching Gradio so they appear
	# even if Gradio prints its own info lines later.
	print('\nRunning on Local URL :', local_url)
	print('Running on WLAN URL  :', lan_url, '\n')

	logger.info(f'Local URL: {local_url}', __name__)
	logger.info(f'Network URL: {lan_url}', __name__)

	ui.launch(server_name = host, server_port = port, favicon_path = 'facefusion.ico', inbrowser = state_manager.get_item('open_browser'))

	# Blocks here so the Python process stays alive and the Gradio server
	# remains reachable from other devices. This is interruptible (Ctrl+C).
	try:
		import threading
		threading.Event().wait()
	except KeyboardInterrupt:
		pass
