# FileTransfer

**FileTransfer** es un script en **Python** que permite la transferencia de ficheros vía TCP/IP

## Uso

### Cliente (envíar)
```bash
$ python cliente.py -h                                          
usage: Cliente que envía mensajes TCP [-h] -s SERVER [-p PORT] -f FILE

options:
  -h, --help           show this help message and exit
  -s, --server SERVER  Dirección IP a mandar
  -p, --port PORT      Puerto donde se va a enviar
  -f, --file FILE      Fichero a enviar
```

### Servidor (recibir)
```bash                                                         
$ python server.py -h
usage: server.py [-h] [-p PORT] [-d DIR]

Servidor que escucha mensajes TCP

options:
  -h, --help       show this help message and exit
  -p, --port PORT  Puerto de escucha
  -d, --dir DIR    Directorio donde se guardarán los ficheros
```

## Requisitos
- Python 3.10 o superior

## Ejemplo de uso
![Imagen](ejemplo.png)