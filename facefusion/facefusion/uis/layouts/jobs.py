import gradio

from facefusion import state_manager
from facefusion.uis.components import about, job_list, job_list_options


def pre_check() -> bool:
	return True


def render() -> gradio.Blocks:
	with gradio.Blocks() as layout:
		with gradio.Row():
			with gradio.Column(scale = 4):
				with gradio.Blocks():
					about.render()
				with gradio.Blocks():
					job_list_options.render()
			with gradio.Column(scale = 11):
				with gradio.Blocks():
					job_list.render()
	return layout


def listen() -> None:
	job_list_options.listen()
	job_list.listen()


def run(ui : gradio.Blocks) -> None:
	# respect configured host/port for LAN access
	host = state_manager.get_item('server_name') or '0.0.0.0'
	port = state_manager.get_item('server_port') or 7860

	try:
		import socket
		sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
		sock.connect(('8.8.8.8', 80))
		lan_ip = sock.getsockname()[0]
		sock.close()
	except Exception:
		lan_ip = '0.0.0.0'

	local_url = f'http://{host}:{port}'
	lan_url = f'http://{lan_ip}:{port}'
	print('\nRunning on Local URL :', local_url)
	print('Running on WLAN URL  :', lan_url, '\n')

	ui.launch(server_name = host, server_port = port, favicon_path = 'facefusion.ico', inbrowser = state_manager.get_item('open_browser'))
