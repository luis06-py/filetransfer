import socket, argparse, os, sys

def main():
	parser = argparse.ArgumentParser("Cliente que envía mensajes TCP")
	parser.add_argument('-s', '--server', required=True, help="Dirección IP a mandar")
	parser.add_argument('-p', '--port', type=int, default=4444, help="Puerto donde se va a enviar")
	parser.add_argument('-f', '--file', required=True, help="Fichero a enviar")
	args = parser.parse_args()

	server = args.server
	port = args.port
	filepath = args.file

	if not os.path.isfile(filepath):
		print (f"El fichero {filepath} no existee.")
		sys.exit(1)
	
	filename = os.path.basename(filepath)

	with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
		s.connect((server, port))
		
		filename_bytes = filename.encode()
		s.sendall(len(filename_bytes).to_bytes(4, 'big'))
		s.sendall(filename_bytes)

		with open(filepath, "rb") as f:
			while True:
				bytes_read = f.read(4096)
				if not bytes_read:
					break
				s.sendall(bytes_read)
		print (f"Fichero {filename} enviado a {server}:{port}")


if __name__ == '__main__':
	try:
		main()
	except Exception as e:
		print (f"Error: {e}")