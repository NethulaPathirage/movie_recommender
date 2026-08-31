import socket

_original_getaddrinfo = socket.getaddrinfo


def force_ipv4():
    def getaddrinfo_ipv4_only(*args, **kwargs):
        responses = _original_getaddrinfo(*args, **kwargs)
        return [r for r in responses if r[0] == socket.AF_INET]
    socket.getaddrinfo = getaddrinfo_ipv4_only