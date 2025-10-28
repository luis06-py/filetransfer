import socket, argparse, os

def getLocalIp():
	try:
		with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
			s.connect(("8.8.8.8", 80))
			return s.getsockname()[0]
	except Exception:
		return "127.0.0.1"

def main():
	parser = argparse.ArgumentParser(description="Servidor que escucha mensajes TCP")
	parser.add_argument('-p', '--port', type=int, default=4444, help='Puerto de escucha')
	parser.add_argument('-d', '--dir', default="recibido", help="Directorio donde se guardarán los ficheros")
	args = parser.parse_args()

	host = '0.0.0.0'
	port = args.port
	save_dir = args.dir

	os.makedirs(save_dir, exist_ok=True)
	ip = getLocalIp()

	with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
		s.bind((host, port))
		s.listen()
	

		print (f"Servidor escuchando en {ip}:{port}...")
		while True:
			conn, addr = s.accept()
			with conn:
				client_ip, client_port = addr
				filename_len_bytes = conn.recv(4)
				if not filename_len_bytes:
					print ("No se ha recibido el nombre del fichero")
					continue

				filename_len = int.from_bytes(filename_len_bytes, 'big')
				filename_bytes = conn.recv(filename_len)
				filename = filename_bytes.decode()

				safe_filename = os.path.basename(filename)
				filepath = os.path.join(save_dir, safe_filename)

				with open(filepath, "wb") as f:
					while True:
						data = conn.recv(4096)
						if not data:
							break
						f.write(data)
				print (f"Fichero recibido desde {client_ip}:{client_port} > {safe_filename}")
				
if __name__ == '__main__':
	try:
		main()
	except KeyboardInterrupt:
		print ("Saliendo...")