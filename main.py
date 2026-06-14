"""
VPN Config Generator - Generate VPN configuration files.
"""
import secrets, os

class VPNConfigGen:
    def wireguard(self, server_ip: str, port: int = 51820, dns: str = "1.1.1.1") -> str:
        priv = secrets.token_hex(32)
        pub = secrets.token_hex(32)
        return f"[Interface]\nPrivateKey = {priv}\nAddress = 10.0.0.2/24\nDNS = {dns}\n\n[Peer]\nPublicKey = {pub}\nEndpoint = {server_ip}:{port}\nAllowedIPs = 0.0.0.0/0\nPersistentKeepalive = 25\n"

    def openvpn(self, server: str, port: int = 1194, proto: str = "udp") -> str:
        return f"client\ndev tun\nproto {proto}\nremote {server} {port}\nresolv-retry infinite\nnobind\npersist-key\npersist-tun\nremote-cert-tls server\ncipher AES-256-CBC\nverb 3\n"

    def save(self, config: str, filename: str = "vpn.conf"):
        with open(filename, "w") as f: f.write(config)
        print(f"Saved: {filename}")

if __name__ == "__main__":
    g = VPNConfigGen()
    g.save(g.wireguard("vpn.example.com"), "wg0.conf")
    g.save(g.openvpn("vpn.example.com"), "client.ovpn")
