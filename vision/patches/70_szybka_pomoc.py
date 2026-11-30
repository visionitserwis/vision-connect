# Vision Connect: "szybka pomoc" - one-off help without installation (24.11.2026, release 11; changed 30.11.2026, release 12).
# When the program FILE NAME ENDS WITH "-pomoc" (VisionConnect-pomoc.exe, also "VisionConnect-pomoc (1).exe"
# after a repeated browser download), the program starts in the upstream "incoming only" mode: a small window
# with the ID, the one-time password, the connection status. The same build under any other name is the full
# program - one build, two uses.
# Release 12:
#  - the rule is the END of the name ("-pomoc"), not the word anywhere (release 11 turned a file named
#    "WERSJA 11 szybka pomoc ... .exe" into quick help by mistake);
#  - quick help always offers the ONE-TIME password (and accepting by click), whatever the settings shared
#    with a full program on the same computer say; the permanent password is never accepted in quick help.
#    In-memory override only (OVERWRITE_SETTINGS) - nothing is written to the settings file;
#  - closing the quick-help window ends the program completely (with its connection window), it does not stay
#    in the background. Done in Rust ("vc-quit" key of main_get_common) and called from the window close handler.
# The file name comes from the portable launcher (RUSTDESK_APPNAME) or, if absent, from the running exe.
# Single-line patterns only (the Windows checkout has CRLF line ends).

edit("src/common.rs", [
    ("pub fn load_custom_client() {",
     "pub fn load_custom_client() {\n"
     "    // Vision Connect: \"szybka pomoc\" when the file name ends with \"-pomoc\" (vision/patches/70_szybka_pomoc.py)\n"
     "    if vc_is_quick_help_name() {\n"
     "        config::HARD_SETTINGS\n"
     "            .write()\n"
     "            .unwrap()\n"
     "            .insert(\"conn-type\".to_owned(), \"incoming\".to_owned());\n"
     "        let mut ow = config::OVERWRITE_SETTINGS.write().unwrap();\n"
     "        ow.insert(\"verification-method\".to_owned(), \"use-temporary-password\".to_owned());\n"
     "        ow.insert(\"approve-mode\".to_owned(), \"\".to_owned());\n"
     "    }"),
])

_p = os.path.join(ROOT, "src/common.rs")
with io.open(_p, "r", encoding="utf-8", newline="") as _f:
    _s = _f.read()
if "fn vc_is_quick_help_name" in _s:
    sys.exit("70_szybka_pomoc.py: common.rs already contains vc_is_quick_help_name")
_s += r'''

// ---- Vision Connect: quick-help file name rule (vision/patches/70_szybka_pomoc.py) ----
/// The quick-help name is "<anything>-pomoc.exe"; a trailing " (1)" added by a browser is ignored.
pub fn vc_quick_help_name_matches(file_name: &str) -> bool {
    let mut s = file_name.trim().to_lowercase();
    if s.ends_with(".exe") {
        s.truncate(s.len() - 4);
    }
    let mut s = s.trim_end().to_string();
    if s.ends_with(')') {
        if let Some(i) = s.rfind('(') {
            let inner = &s[i + 1..s.len() - 1];
            if !inner.is_empty() && inner.chars().all(|c| c.is_ascii_digit()) {
                s = s[..i].trim_end().to_string();
            }
        }
    }
    s.ends_with("-pomoc")
}

pub fn vc_is_quick_help_name() -> bool {
    let name = std::env::var(PORTABLE_APPNAME_RUNTIME_ENV_KEY)
        .ok()
        .or_else(|| {
            std::env::current_exe()
                .ok()
                .and_then(|p| p.file_name().map(|n| n.to_string_lossy().to_string()))
        })
        .unwrap_or_default();
    vc_quick_help_name_matches(&name)
}
'''
with io.open(_p, "w", encoding="utf-8", newline="") as _f:
    _f.write(_s)
print("patched src/common.rs (appended)")

edit("src/flutter_ffi.rs", [
    ("pub fn main_get_common(key: String) -> String {",
     "pub fn main_get_common(key: String) -> String {\n"
     "    if key == \"vc-quit\" {\n"
     "        // Vision Connect: end quick help completely - this process and its children (connection window)\n"
     "        #[cfg(windows)]\n"
     "        {\n"
     "            use std::os::windows::process::CommandExt;\n"
     "            let _ = std::process::Command::new(\"taskkill\")\n"
     "                .args([\"/F\", \"/T\", \"/PID\"])\n"
     "                .arg(std::process::id().to_string())\n"
     "                .creation_flags(0x08000000)\n"
     "                .spawn();\n"
     "            std::thread::sleep(std::time::Duration::from_millis(1500));\n"
     "        }\n"
     "        std::process::exit(0);\n"
     "    }"),
])

edit("flutter/lib/desktop/widgets/tabbar_widget.dart", [
    ("    mainWindowClose() async => await windowManager.hide();",
     "    // Vision Connect: closing the quick-help window ends the program (vision/patches/70_szybka_pomoc.py)\n"
     "    if (isMainWindow && isWindows && bind.isIncomingOnly()) {\n"
     "      bind.mainGetCommonSync(key: 'vc-quit');\n"
     "      return;\n"
     "    }\n"
     "    mainWindowClose() async => await windowManager.hide();"),
])
print("Vision Connect: quick help (name ends with -pomoc, one-time password, full quit on close).")
