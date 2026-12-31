# Node's names for the platform, not RPM's: the build target and the
# prebuilds trimming are derived from them.
%ifarch x86_64
%global node_arch x64
%global node_machine 62
%endif
%ifarch aarch64
%global node_arch arm64
%global node_machine 183
%endif

# ALT rpm does not define the AppStream metainfo directory.
%global _metainfodir %_datadir/metainfo

# The app directory carries dozens of upstream prebuilt ELF binaries (Node
# native modules): they carry no DWARF and must not be stripped or fed to
# find-debuginfo/find-requires/find-provides.
%global __strip /bin/true

Name: t3code
Version: 0.1.18
Release: alt1

Summary: Control plane for coding agents
License: MIT
Group: Development/Other

Url: https://t3.codes
Vcs: https://github.com/pingdotgg/t3code
Packager: Nazarov Denis <nenderus@altlinux.org>

# The whole app directory is vendored prebuilt upstream code: no debuginfo,
# and the dependency scanners must not read the JS shebangs (they would
# require /usr/bin/node, the wrong major) or the ELF prebuilds (private
# libraries must not provide or require). N-API addons carry unresolved
# napi_* symbols by design (resolved by the node runtime), so the local
# unresolved check is noise; girar's check does not look into
# %_libexecdir.
%add_debuginfo_skiplist %_libexecdir/%name
%add_findreq_skiplist %_libexecdir/%name/*
%add_findprov_skiplist %_libexecdir/%name/*
%set_verify_elf_method unresolved=skip

# https://github.com/pingdotgg/t3code/archive/v%version/%name-%version.tar.gz
Source0: %name-%version.tar
# The npm dependency tree, committed unpacked (pnpm install, workspace
# filters of the upstream Nix build): pnpm lays out node_modules per
# workspace project, so the tarball carries the root virtual store and
# every project's node_modules in their source-tree positions.
Source1: vendor-node.tar
# The cargo dependency trees of the native snapshot/resource helpers
# (native/{kde,hyprland}-snap-shot, native/resource-monitor), committed
# unpacked per crate together with the cargo vendor config.
Source2: %name-cargo-vendor-%version.tar

# Stop the CLI from fetching and executing code from GitHub at run time.
# Each patch header says what it stops and which environment variable
# restores upstream behaviour.
Patch0: %name-no-self-update.patch
# Prefer the browser from T3CODE_BROWSER_PATH (set by the wrapper) over
# downloading chrome-headless-shell into the home directory.
Patch1: %name-use-system-browser.patch

BuildRequires: node26
# Bun's shell resolves its own executable through /proc; vite's native
# helpers may do the same.
BuildRequires: /proc
# The snapshot/resource helpers are Rust crates (built offline against the
# vendored closures); the browser import helper is a single C file compiled
# by the desktop build task.
BuildRequires: rustc rust-cargo
BuildRequires: gcc pkgconfig(libsecret-1)
BuildRequires: jq
# Upstream supports x86_64 and aarch64 on Linux.
ExclusiveArch: x86_64 aarch64

Requires: node26
Requires: git-core
# T3 Connect (remote access) shells out to cloudflared; the preview browser
# uses the system chromium instead of the managed download (Patch1).
Requires: cloudflared
Requires: chromium
# Native Node modules of the CLI (onnxruntime-node, koffi, @napi-rs/*)
# link libstdc++/libgcc; find-requires is off for the app directory.
Requires: libstdc++6 libgcc1

%description
%name is an open-source control plane for coding agents: one interface
for Claude Code, Codex, OpenCode and other harnesses, with thread
history, permissions and remote access to the machines that run them.

This package provides the t3 CLI (server and command line client); the
desktop client is packaged separately as %name-desktop. It does not
update itself or download managed runtimes (cloudflared, preview
browser) into the home directory: T3CODE_ALLOW_SELF_UPDATE=1 restores
upstream behaviour.

This is an unofficial package built from the upstream sources.

%package desktop
Summary: Desktop client for %name, the coding agent control plane
Group: Development/Other
# The desktop is built from the same sources and talks to the packaged
# server: they must not run against a mismatched one.
Requires: %name = %EVR
# The desktop itself is an Electron app run against the system electron;
# koffi loads Vulkan for the Read Aloud plugin through dlopen (rpm does
# not see the dlopen, hence the explicit requirement).
Requires: electron
Requires: libvulkan1

%description desktop
%name-desktop is the desktop client of %name, an Electron app that
runs the packaged t3 server in-process. It does not update itself:
the updater recognizes a missing update feed and points at the package
instead, updates arrive with the package.

This is an unofficial package built from the upstream sources.

%prep
# Source1 (the committed dependency tree) unpacks beside the source with
# its wrapper prefix stripped, so the node_modules layout lands exactly
# in its source-tree positions; the cargo vendors unpack beside the
# crates they belong to.
%setup
tar -xf %_sourcedir/vendor-node.tar --strip-components=1
%patch0 -p1
%patch1 -p1
tar -xf %_sourcedir/%name-cargo-vendor-%version.tar -C native --strip-components=1

%build
export HOME="$PWD/.home"
export TMPDIR="$PWD/.tmp"
%__mkdir_p "$HOME" "$TMPDIR"

# The build tools resolve `node` from PATH; the versioned interpreter is
# the one this package requires.
%__mkdir_p .node-bin
ln -s /usr/bin/node26 .node-bin/node
export PATH="$PWD/.node-bin:$PATH"

# Stamp the release version into the package manifests: the tagged tree
# still carries the previous version (the manifest bump lands on main
# after the tag), and every module reads its version from the manifest -
# the upstream release script, run by the Nix build too. Needs the
# scripts workspace node_modules shipped in vendor-node.
node26 scripts/update-release-package-versions.ts %version
# Run the upstream desktop build: the t3 server bundle (apps/server/dist)
# depends on the @t3tools/web build, and the desktop build packs
# apps/desktop/dist-electron and the browser-secret helper. The manifests
# already carry the release version, so without git the build resolves it
# from them (resolveTaggedSourceVersion) - no release script stamping
# needed.
node_modules/.bin/vp run --filter @t3tools/desktop --filter t3 build

# The native snapshot/resource helpers: cargo builds offline against the
# vendored closures; the vendor directory path in the config is turned
# absolute so the layered CARGO_HOME config finds it.
export CARGO_NET_OFFLINE=true
for crate in kde-snap-shot hyprland-snap-shot resource-monitor; do
    cargo_home="$PWD/native/$crate/.cargo-home"
    %__mkdir_p "$cargo_home"
    sed "s|^directory = .*|directory = \"$PWD/native/$crate/vendor\"|" \
        "native/$crate/vendor-config.toml" > "$cargo_home/config.toml"
    CARGO_HOME="$cargo_home" cargo build --locked --release \
        --manifest-path "native/$crate/Cargo.toml"
done

#
# Shell completions: the CLI renders them from the command tree of this
# very binary, so the shipped files always match the packaged commands.
#

for shell in bash zsh fish; do
    node26 apps/server/dist/bin.mjs --completions "$shell" > "t3.$shell"
done

%install
appdir=%buildroot%_libexecdir/%name

# The app directory layout the packaged desktop resolves at run time
# (rootDir === appPath here, see DesktopEnvironment.ts): the pnpm virtual
# store at the root, the server (entry + runtime-external node_modules,
# with the web UI bundled into dist/client) and the desktop.
%__mkdir_p "$appdir"
cp -r --parents \
    node_modules \
    apps/server/node_modules apps/server/dist \
    apps/desktop/node_modules apps/desktop/dist-electron \
    "$appdir/"

# Electron derives the app name, and with it the safeStorage keyring
# identity, from `productName` or `name`. Use `t3code` like the official
# builds so encrypted data stays readable across rebrands.
jq '.name = "t3code" | del(.productName)' \
    apps/desktop/package.json > "$appdir/apps/desktop/package.json"

# Window icon used by the packaged desktop.
%__install -Dpm 0644 assets/prod/black-universal-1024.png \
    "$appdir/apps/desktop/prod-resources/icon.png"

# The GNOME screenshot capture extension ships as plain files.
%__cp -a apps/desktop/gnome-extension "$appdir/apps/desktop/gnome-extension"

# The browser import helper, built by the desktop build task, and the
# snapshot helpers, built above, at the unpackaged resource paths the
# app resolves them from.
%__install -Dpm 0755 native/browser-secret/build/%node_arch/t3-browser-secret \
    "$appdir/apps/desktop/prod-resources/browser-secret/t3-browser-secret"
%__install -Dpm 0755 native/kde-snap-shot/target/release/t3-kde-snap-shot \
    "$appdir/native/kde-snap-shot/target/release/t3-kde-snap-shot"
%__install -Dpm 0755 native/hyprland-snap-shot/target/release/t3-hyprland-snap-shot \
    "$appdir/native/hyprland-snap-shot/target/release/t3-hyprland-snap-shot"
%__cp -a native/hyprland-snap-shot/protocols \
    "$appdir/native/hyprland-snap-shot/protocols"

# Drop dangling workspace links and source maps like the upstream
# packaging does.
find "$appdir" \( -xtype l -o -name '*.map' \) -delete

# Keep only the native prebuilds of this platform. Two layouts exist:
# per-platform directories (prebuilds/linux-x64) and flat per-platform
# files (index.linux-arm64-gnu.node); valid linux files may carry neutral
# names (koffi.node, binding.node), so the flat layout is matched by the
# ELF machine field of the header - the same check the upstream
# browser-secret build script performs.
%__rm -rf "$appdir/apps/server/node_modules/node-pty/third_party/conpty"
find "$appdir/node_modules" -type d -path '*/prebuilds/*' \
    ! -path "*/prebuilds/linux-%{node_arch}*" -prune \
    -exec %__rm -r {} +
find "$appdir/apps/server/node_modules/onnxruntime-node/bin/napi-v6" \
    -mindepth 2 -maxdepth 2 \
    ! -path "*/linux/%{node_arch}" -exec %__rm -r {} +
find "$appdir" -type f -name '*.node' \
    \( -name '*musl*' -o -name '*android*' -o -name '*freebsd*' \
       -o -name '*openbsd*' -o -name '*sunos*' -o -name '*aix*' \) -delete
# musl builds also hide in per-libc directories (koffi's musl_x64): their
# ELF machine matches, so only the directory name tells them apart.
find "$appdir" -depth -type d -name 'musl*' -exec %__rm -rf {} +
find "$appdir" -type f -name '*.node' | while read -r f; do
    machine="$(od -An -tu2 -j18 -N2 "$f" | tr -d ' ')"
    [ "$machine" = "%{node_machine}" ] || %__rm -f "$f"
done

# The t3 CLI wrapper: env defaults replace the upstream managed downloads
# (self-updates are refused by Patch0, the preview browser and cloudflared
# come from the system); every variable stays user-overridable.
%__install -Dpm 0755 /dev/stdin %buildroot%_bindir/t3 <<EOF
#!/bin/sh
export T3CODE_TELEMETRY_ENABLED="\${T3CODE_TELEMETRY_ENABLED:-false}"
export T3CODE_CLOUDFLARED_PATH="\${T3CODE_CLOUDFLARED_PATH:-%_bindir/cloudflared}"
export T3CODE_BROWSER_PATH="\${T3CODE_BROWSER_PATH:-%_bindir/chromium}"
exec /usr/bin/node26 %_libexecdir/%name/apps/server/dist/bin.mjs "\$@"
EOF

# The desktop launcher: the system electron against the app directory.
# ELECTRON_FORCE_IS_PACKAGED is deliberately not set: with it the app
# would start staging its own t3 command into the user's home (see
# DesktopCliShim.ts), shadowing the packaged one. The Wayland/X11 choice
# is made here: the ALT electron's ozone-platform-hint=auto only
# resolves through WAYLAND_DISPLAY (absent in, e.g., a manager-launched
# shell), so when a Wayland socket is reachable the backend is passed
# explicitly; otherwise electron picks X11 itself.
%__install -Dpm 0755 /dev/stdin %buildroot%_bindir/%name-desktop <<EOF
#!/bin/sh
export T3CODE_TELEMETRY_ENABLED="\${T3CODE_TELEMETRY_ENABLED:-false}"
export T3CODE_CLOUDFLARED_PATH="\${T3CODE_CLOUDFLARED_PATH:-%_bindir/cloudflared}"
export T3CODE_BROWSER_PATH="\${T3CODE_BROWSER_PATH:-%_bindir/chromium}"
export T3CODE_DESKTOP_LAUNCHER_PATH="%_bindir/%name-desktop"
wayland=
if [ -n "\${XDG_RUNTIME_DIR:-}" ]; then
    if [ -n "\${WAYLAND_DISPLAY:-}" ] && [ -S "\$XDG_RUNTIME_DIR/\$WAYLAND_DISPLAY" ]; then
        wayland=1
    elif [ -S "\$XDG_RUNTIME_DIR/wayland-0" ]; then
        wayland=1
    fi
fi
if [ -n "\$wayland" ]; then
    exec %_bindir/electron --ozone-platform=wayland %_libexecdir/%name/apps/desktop "\$@"
fi
exec %_bindir/electron %_libexecdir/%name/apps/desktop "\$@"
EOF

# Desktop entry. The Wayland app_id and X11 WM_CLASS come from the app's
# own linuxDesktopEntryName (DesktopEarlyElectronStartup.ts), so the file
# is named after it; the URL scheme matches the one the app handles.
%__install -Dpm 0644 /dev/stdin \
    %buildroot%_datadir/applications/com.t3tools.T3Code.desktop <<EOF
[Desktop Entry]
Type=Application
Name=T3 Code
GenericName=Coding Agent Control Plane
Comment=One interface for your coding agents
Exec=%name-desktop %%U
Icon=%name
Terminal=false
Categories=Development;
MimeType=x-scheme-handler/t3code;
StartupWMClass=com.t3tools.T3Code
EOF

# Icons for menus and app grids (hicolor's index.theme stops at 512x512).
%__install -Dpm 0644 assets/prod/t3-black-web-favicon-16x16.png \
    %buildroot%_datadir/icons/hicolor/16x16/apps/%name.png
%__install -Dpm 0644 assets/prod/t3-black-web-favicon-32x32.png \
    %buildroot%_datadir/icons/hicolor/32x32/apps/%name.png
%__install -Dpm 0644 assets/prod/t3-black-web-icon-192x192.png \
    %buildroot%_datadir/icons/hicolor/192x192/apps/%name.png
%__install -Dpm 0644 assets/prod/t3-black-web-icon-512x512.png \
    %buildroot%_datadir/icons/hicolor/512x512/apps/%name.png
%__install -Dpm 0644 assets/prod/logo.svg \
    %buildroot%_datadir/icons/hicolor/scalable/apps/%name.svg

# AppStream metadata: upstream ships it (apps/desktop/resources/linux),
# the launchable follows the desktop entry name this package ships.
%__mkdir_p %buildroot%_metainfodir
sed -e 's|<launchable type="desktop-id">t3code.desktop</launchable>|<launchable type="desktop-id">com.t3tools.T3Code.desktop</launchable>|' \
    apps/desktop/resources/linux/com.t3tools.t3code.metainfo.xml \
    > %buildroot%_metainfodir/com.t3tools.t3code.metainfo.xml

# Shell completions generated in %%build.
%__mkdir_p %buildroot%_datadir/bash-completion/completions \
           %buildroot%_datadir/zsh/site-functions \
           %buildroot%_datadir/fish/vendor_completions.d
%__install -pm 0644 t3.bash %buildroot%_datadir/bash-completion/completions/%name
%__install -pm 0644 t3.zsh %buildroot%_datadir/zsh/site-functions/_%name
%__install -pm 0644 t3.fish %buildroot%_datadir/fish/vendor_completions.d/%name.fish

%check
# The t3 wrapper resolves the final paths, which the buildroot does not
# have yet; run the server entry directly.
node26 %buildroot%_libexecdir/%name/apps/server/dist/bin.mjs --version
node26 %buildroot%_libexecdir/%name/apps/server/dist/bin.mjs --version | grep -F "%version"
test -x %buildroot%_bindir/t3
test -s %buildroot%_datadir/bash-completion/completions/%name
test -s %buildroot%_datadir/zsh/site-functions/_%name
test -s %buildroot%_datadir/fish/vendor_completions.d/%name.fish

# The speech native modules load outside electron, too (node26), and the
# transcribe CPU backend is present.
cd %buildroot%_libexecdir/%name/apps/server
node26 --input-type=module -e '
import "onnxruntime-node";
import { getAvailableBackends } from "transcribe-cpp";
if (!getAvailableBackends().some((backend) => backend.kind === "cpu")) {
  throw new Error("Native speech CPU backend is unavailable");
}
'

# The desktop launcher resolves an electron to run and the app directory
# exists with its entry point.
test -x %buildroot%_bindir/%name-desktop
test -f %buildroot%_libexecdir/%name/apps/desktop/package.json
test -f %buildroot%_libexecdir/%name/apps/desktop/dist-electron/boot.cjs

%files
%doc LICENSE README.md
%_bindir/t3
%_datadir/bash-completion/completions/%name
%_datadir/zsh/site-functions/_%name
%_datadir/fish/vendor_completions.d/%name.fish

%files desktop
%_bindir/%name-desktop
%_libexecdir/%name
%_datadir/applications/com.t3tools.T3Code.desktop
%_datadir/icons/hicolor/*/apps/%name.png
%_datadir/icons/hicolor/scalable/apps/%name.svg
%_metainfodir/com.t3tools.t3code.metainfo.xml

%changelog
* Thu Dec 31 2026 Nazarov Denis <nenderus@altlinux.org> 0.1.18-alt1
- Initial build
