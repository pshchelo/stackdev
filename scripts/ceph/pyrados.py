"""
Python interface to basically run `ceph ...` commands
"""
from ceph_argparse import json_command
import rados


r = rados.Rados(
    # client name, mandatory
    name="client.admin",
    # cluster name for multicluster setups, optional
    clustername=None,  # default for single cluster setups
    # full path to ceph conf file, mandatory even with default path
    conffile="",  # empty string for default file location
    # additional config overrides, optional
    conf={},
)
r = rados.Rados(name="client.admin", conffile="")
r.connect()


# ret: int - return code
# outbuf: bytes - stdout
# outs: str - stderr
ret, outbuf, outs = json_command(
    # authorized and connected rados client
    r,  # rados.Rados
    # target of command, different for different commands
    target=("mon",),  # Tuple[str, Optional[str]] = ('mon', '')
    # the actual command to execute
    prefix="auth get",  # Optional[str] = None
    # dict to pass key-valued args, check help of commands or json outputs to get a hint on what key might be for a positional arg
    # pass format=json if you aim to parse output into a dict
    argdict={"entity": "client.foo", "format": "json"},  # Optional[dict] = None
    # for commands that accept incoming raw data (to store for example), this is the bytes / bytestream for those
    inbuf=b'',  # Optional[bytes] = b''
    # timeout for the operation
    timeout=60,  # Optional[int] = 0
    # verbose logging
    verbose=False,  # Optional[bool] = False
)
