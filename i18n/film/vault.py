"""Licensed music travels encrypted: the build machine works out its own key from a secret only it has. python3 vault.py pub | seal FILE OUT PUBHEX | open IN OUT  Author: Flavio Negri."""
import sys,os
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey as P,X25519PublicKey as U
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes,serialization as S
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305 as C
kd=lambda b,i:HKDF(hashes.SHA256(),32,b'scaitechs-music-vault',i).derive(b); raw=lambda u:u.public_bytes(S.Encoding.Raw,S.PublicFormat.Raw)
mine=lambda:P.from_private_bytes(kd(os.environ['VAULT_SEED'].encode(),b'x25519'))
if sys.argv[1]=='pub': print(raw(mine().public_key()).hex())
if sys.argv[1]=='seal': e=P.generate(); k=kd(e.exchange(U.from_public_bytes(bytes.fromhex(sys.argv[4]))),b'file'); open(sys.argv[3],'wb').write(raw(e.public_key())+C(k).encrypt(b'\0'*12,open(sys.argv[2],'rb').read(),None))
if sys.argv[1]=='open': b=open(sys.argv[2],'rb').read(); k=kd(mine().exchange(U.from_public_bytes(b[:32])),b'file'); open(sys.argv[3],'wb').write(C(k).decrypt(b'\0'*12,b[32:],None))
