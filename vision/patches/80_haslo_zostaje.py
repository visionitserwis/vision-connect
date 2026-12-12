# Vision Connect release 13 (TEST): the saved password is kept (10.12.2026, Albert's decision).
# Upstream RustDesk, in LoginConfigHandler::handle_peer_info (src/client.rs), erases the saved
# password of a peer after a successful login when "Remember password" is NOT ticked. For a
# technician who connects to the same computer again and again that means retyping the password
# every time. With this patch the saved password stays.
# NOT touched on purpose: the removal after "Wrong Password" (handle_login_error), so a changed or
# mistyped password is still forgotten and asked for again.
# Single-line patterns on purpose (the Windows checkout has CRLF line ends).

_p = os.path.join(ROOT, "src/client.rs")
with io.open(_p, "r", encoding="utf-8", newline="") as _f:
    _s = _f.read()
if _s.count("                config.password = Default::default();") != 1:
    sys.exit("80_haslo_zostaje.py: expected exactly one 'config.password = Default::default();' in src/client.rs")
if _s.count('                log::debug!("remove password of {}", self.id);') != 1:
    sys.exit("80_haslo_zostaje.py: expected exactly one 'remove password' log line in src/client.rs")

edit("src/client.rs", [
    ('                config.password = Default::default();',
     '                // Vision Connect: keep the saved password (vision/patches/80_haslo_zostaje.py)'),
    ('                log::debug!("remove password of {}", self.id);',
     '                log::debug!("keep saved password of {}", self.id);'),
])
print("Vision Connect: saved password is no longer erased when 'Remember password' is off.")
