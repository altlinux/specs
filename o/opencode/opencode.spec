# bun build --compile appends its payload past everything the ELF headers
# describe; eu-strip rewrites the file and drops the payload, and the result
# aborts at startup. So there is no debuginfo package and rpm must not strip.
%global __strip /bin/true

# Node's names for the platform, not RPM's: the build target is derived from
# them and the dist directory is named after them.
%ifarch x86_64
%global node_arch x64
%endif
%ifarch aarch64
%global node_arch arm64
%endif

# The build produces one bun-compiled CLI, shared by /usr/bin and the desktop
# client (which resolves it from PATH, see the desktop client's comments in
# the %%build section). OPENCODE_TARGET pins upstream's build script to that
# one target: the plain flavour for the architecture.
%ifarch x86_64
%global cli_target linux-x64
%global cli_dist cli-linux-x64
%endif
%ifarch aarch64
%global cli_target linux-arm64
%global cli_dist cli-linux-arm64
%endif

# ALT rpm does not define the AppStream metainfo directory.
%global _metainfodir %_datadir/metainfo

# Since 2.4.5 upstream bundles ripgrep into release builds: the CLI build
# script downloads the release archive from GitHub unless the extracted tree
# already sits in packages/cli/.cache/ripgrep (seeded in %%build below). The
# version and the platform -> archive mapping live in
# packages/core/src/ripgrep/release.ts; the archives are pinned there by
# sha256, which the build script verifies on every use.
%global rg_version 16.0.0
# The ghostty-vt engine pin (see Source9/Source10 below; matches upstream's
# crates/terminal/build_support.rs).
%define ghostty_commit 83fb95624b0439ee660c2679b43b38c8b63769cd
%ifarch x86_64
%global rg_platform x86_64-unknown-linux-musl
%endif
%ifarch aarch64
%global rg_platform aarch64-unknown-linux-gnu
%endif

Name: opencode
Version: 2.7.0
Release: alt1

Summary: AI coding agent for the terminal
License: MIT
Group: Development/Other
Url: https://%name.ai
Vcs: https://github.com/anomalyco/%name
Packager: Nazarov Denis <nenderus@altlinux.org>

# bun build --compile output carries no DWARF and breaks under eu-strip (see
# %%__strip at the top), so the binary is deliberately without debuginfo: keep
# find-debuginfo off it (this also silences the brp "stripped ELF" warning).
%add_debuginfo_skiplist %_bindir/%name
# The daemon binary from the vendor tree is an upstream release artifact:
# no debuginfo, keep find-debuginfo off it too.
%add_debuginfo_skiplist %_bindir/%{name}-pty

# https://github.com/anomalyco/%name/archive/v%version/%name-%version.tar.gz
Source: %name-%version.tar
# The npm dependency tree, committed unpacked. Both the CLI (bun build
# --compile) and the desktop client (electron-vite) need it on disk and it
# cannot be built from a plain release tarball; see opencode_vendor.
Source1: %name-vendor-%version.tar
# The tree-sitter grammars the highlighter would otherwise download at run
# time, and the patch that points the parser table at them.
Source2: %name-tree-sitter-%version.tar
Source3: %{name}_grammars
Source4: %{name}_vendor
# The ripgrep release archives the CLI build embeds into the binary; see the
# %%build comment. Static names: the version pins ripgrep, not opencode.
Source5: ripgrep-16.0.0-x86_64-unknown-linux-musl.tar.gz
Source6: ripgrep-16.0.0-aarch64-unknown-linux-gnu.tar.gz
# The cargo dependency tree of the desktop client (packages/desktop, a Rust
# workspace on the Rune framework), committed unpacked: the closure covers
# crates.io plus the git-pinned rune framework, and the guest wasm builds
# (tools/terminal-wasm, the rune spell/mermaid engines) share the directory.
# Produced by cargo vendor; see opencode_webbuild. The rune-cli/ subtree
# stages the `rune split` tool of the same pinned revision (a synthetic
# workspace of the crates the tool needs, with its own vendored closure):
# since 2.6.7 the browser bundle is cut into a main chunk plus lazy chunks,
# and rune-cli/scripts/web-chunk-loader.mjs ships as the page's loader.
Source7: %name-cargo-vendor-%version.tar
# Builds the browser (WebAssembly) bundle the CLI embeds for `opencode
# serve`: a bash port of upstream's scripts/web.ps1, which needs PowerShell
# and is otherwise unchanged. See the %%build comment.
Source8: %{name}_webbuild
# The Ghostty VT engine sources the terminal.wasm guest of the browser
# bundle and the desktop's terminal crate both compile: the full ghostty
# tree at the pin, committed unpacked like the other vendored trees and
# exported by gear. Built offline in %%build via GHOSTTY_SOURCE_DIR and
# GHOSTTY_ZIG_SYSTEM_DIR with the distribution Zig. The full tree, not
# upstream's vt-source subset: the subset lacks the hwy/wuffs parts the
# native build compiles.
# https://github.com/ghostty-org/ghostty/archive/%ghostty_commit/ghostty-%ghostty_commit.tar.gz
Source9: ghostty-%ghostty_commit.tar
# The Zig packages the pinned tree's build.zig.zon pulls (with the
# transitive closure), pre-fetched into the layout `zig build --system`
# consumes; generated from the dependency graph of the pinned commit.
Source10: ghostty-zig-packages-%ghostty_commit.tar
# Upstream's build script fails unless bun satisfies a caret range around the
# version it pins. The range is satisfied by the distribution bun, so the patch
# is inert today; kept because both versions float and a major bump on either
# side would otherwise stop the build over upstream's convenience.
Patch0: %name-relax-bun-version.patch
# Stop the binary fetching and executing code over the network at run time.
# Each patch header says what it stops and which environment variable restores
# upstream behaviour.
Patch1: %name-no-self-update.patch
Patch2: %name-no-runtime-npm-install.patch
# Point the highlighter's parser table at the vendored grammars instead of
# GitHub URLs (generated by opencode_grammars).
Patch3: %name-local-grammars.patch
# Re-export from bun's builtin ws only the names every bun provides: the
# missing two killed the server at module parse for binaries compiled with
# older bun (ALT #61782, p11's #61486).
Patch6: %name-ws-named-exports.patch
# Run the packaged opencode-pty daemon from PATH instead of unpacking the
# embedded copy into ~/.cache/opencode/bin at run time (ALT #61781).
Patch9: %name-pty-system-path.patch

BuildRequires: bun
# Bun's shell resolves its own executable through /proc; without this the
# hasher build root gets a stub /proc and that fails.
BuildRequires: /proc
# The desktop client and its embedded browser bundle are one Rust workspace
# plus three self-contained wasm guest crates, all built offline against the
# vendored closure (Source7), which also carries the wasm-bindgen-cli source
# (its version has to match the wasm-bindgen crate exactly, and the
# distribution CLI is one patch release behind upstream's pin, so the CLI is
# built from Source7 first); binaryen's wasm-opt runs the size pass on the
# guest modules; cmake builds the vendored libmimalloc-sys patch. The rest
# is what the workspace links: fontconfig and xkbcommon for the text stack,
# wayland/x11/xcb for the windowing, dbus for notifications and media keys,
# udev for the device watcher, and the OpenSSL headers ureq's native-TLS
# corner pulls.
BuildRequires: rustc rust-cargo rust-wasm32-unknown-unknown-target
BuildRequires: binaryen cmake zig
BuildRequires: pkgconfig(fontconfig) pkgconfig(xkbcommon)
BuildRequires: pkgconfig(wayland-client) pkgconfig(wayland-cursor)
BuildRequires: pkgconfig(x11) pkgconfig(xcb) pkgconfig(dbus-1)
BuildRequires: pkgconfig(libudev) pkgconfig(libssl)
# Upstream supports x86_64 and aarch64 only.
ExclusiveArch: x86_64 aarch64
# The tree-sitter grammars (Patch3) are read by the TUI of this very binary,
# and the server shells out to these tools.
Requires: ripgrep
Requires: git-core
# Former noarch data subpackage: the grammars serve the terminal client
# alone, and the desktop client requires this package anyway, so the split
# had no second consumer. Take over the installed instances on upgrade.
Provides: %name-common = %EVR
Obsoletes: %name-common < %EVR

%description
%name is an AI coding agent that runs in the terminal. It works with a
range of model providers, reads and edits files in a project, runs commands,
and keeps a session history.

This package is the command line client; the desktop client is packaged
separately as %name-desktop. It does not update itself or download syntax
highlighting grammars from GitHub. Installing and refreshing plugins from
the configuration works as upstream; downloading provider SDKs is refused
unless OPENCODE_ALLOW_NPM_INSTALL=1 is set.

%package desktop
Summary: Desktop client for %name, the AI coding agent
Group: Development/Other
# The server the client talks to is the packaged CLI binary itself: the
# desktop client is built from the same sources and must not run against a
# mismatched one.
Requires: %name = %EVR
# The windowing and render stack: Vulkan through dlopen (rpm does not see
# the dlopen, hence the explicit requirement), plus the libraries the
# workspace links directly.
Requires: libvulkan1
Requires: libfontconfig1 libxkbcommon
Requires: libwayland-client libX11 libxcb
Requires: libdbus libudev1

%description desktop
%name-desktop is the native desktop client of %name, built on the Rust
Rune framework (WebGPU/Vulkan rendering with a GLES fallback for machines
without hardware Vulkan). It runs the packaged %name binary as its server;
it ships the syntax highlighting grammars and shells out to ripgrep and
git itself.

The client does not update itself: the updater recognizes a package
manager install and points at the package instead. Updates arrive with the
package. The embedded browser downloads its engine and the Office preview
downloads its sidecar from opencode.ai on first use, like upstream.

%prep
# Source1 (the committed dependency tree: node_modules and the per-workspace
# symlink farms) and Source2 (the vendored grammars) are laid over the source.
%setup -a 1 -a 2
%patch0 -p1
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch6 -p1
%patch9 -p1
# This bunfig only configures `bun test`/dev preloads, which the build does
# not run.
%__rm -f packages/cli/bunfig.toml
# Source7 (the cargo dependency tree of the desktop client) unpacks beside
# the source; the tarball carries the gear name= prefix, strip it. The
# web-build script (Source8) and the two ripgrep archives stay in
# %_sourcedir.
tar -xf %_sourcedir/%name-cargo-vendor-%version.tar \
    -C packages/desktop --strip-components=1
# Since 2.6.6 upstream vendors libmimalloc-sys in-tree as a [patch.crates-io]
# path dependency (packages/desktop/vendor/libmimalloc-sys) - the same
# directory the vendored closure unpacks into (the tar above). Scanning the
# vendored-source replacement requires every subdirectory to carry a checksum
# manifest, and the path copy ships none; generate one (sha256 per file, no
# package digest - this crate does not come from a .crate file).
cd packages/desktop/vendor/libmimalloc-sys
{
    printf '{"$comment":"Written by the package build so the vendored-source directory scan accepts this [patch] path copy.","files":{'
    sep=
    find . -type f ! -name .cargo-checksum.json | LC_ALL=C sort | \
    while read -r f; do
        printf '%s"%s":"%s"' "$sep" "${f#./}" "$(sha256sum "$f" | cut -d" " -f1)"
        sep=,
    done
    printf '},"package":null}\n'
} > .cargo-checksum.json
cd - >/dev/null

%build
export HOME="$PWD/.home"
export BUN_INSTALL_CACHE_DIR="$PWD/.bun-cache"
export TMPDIR="$PWD/.tmp"
%__mkdir_p "$HOME" "$BUN_INSTALL_CACHE_DIR" "$TMPDIR"
# The version has to be explicit: upstream derives release builds' versions
# from its release workflow. "latest" is the release channel; the build
# script refuses a latest-channel build without a version.
export OPENCODE_VERSION="%version"
export OPENCODE_CHANNEL=latest

# Seed the ripgrep cache the CLI build reads (packages/cli/script/ripgrep.ts):
# upstream's script takes its offline path when the extracted tree is already
# in place, so no archive is fetched from GitHub at build time. Layout must
# match exactly: <cache>/<version>-<platform>/ripgrep-<version>-<platform>/rg.
rgcache=packages/cli/.cache/ripgrep/%rg_version-%rg_platform
%__mkdir_p "$rgcache"
%__tar -xzf %_sourcedir/ripgrep-%rg_version-%rg_platform.tar.gz -C "$rgcache"

#
# Desktop client (the native Rune client) and its browser bundle.
#

# The build's identity. OPENCODE_RUNE_BUILD_CHANNEL stays unset on purpose: a
# channel-less build reports "local", and the updater disables itself for a
# local build ("This build is updated outside OpenCode, for example by your
# package manager") - any named channel would make it run against upstream's
# feed for that channel. The window title, the Wayland app_id and the URL
# scheme the package handles are set explicitly instead of following the
# channel's defaults.
export OPENCODE_RUNE_VERSION="%version"
export OPENCODE_RUNE_URL_SCHEME=opencode
export OPENCODE_RUNE_BUNDLE_ID=ai.opencode.desktop
export OPENCODE_RUNE_WINDOW_TITLE=OpenCode

cd packages/desktop
# Stamps %version into apps/desktop/Cargo.toml and Cargo.lock (the crate
# otherwise reads 0.0.1), so `opencode-desktop --version` reports it and
# --locked keeps passing.
apps/desktop/scripts/set-crate-version.sh "$PWD" "%version"

# cargo's offline setup: the source replacement cargo vendor itself emits
# (vendor-config.toml, shipped in the closure), with the vendor directory
# turned into an absolute path so the same config also serves the guest wasm
# builds under guests/ and tools/. The upstream .cargo/config.toml that
# carries the wasm32 rustflags and the bundled SQLite trim flags stays in
# place; the CARGO_HOME config layers the replacement on top of it.
export CARGO_HOME="$PWD/.cargo-home"
export CARGO_NET_OFFLINE=true
%__mkdir_p "$CARGO_HOME"
sed "s|^directory = .*|directory = \"$PWD/vendor\"|" vendor-config.toml \
    > "$CARGO_HOME/config.toml"

# The browser (WebAssembly) bundle `opencode serve` embeds: the same Rust
# workspace built for wasm32, plus three self-contained guest modules. Since
# 2.6.0 the embedded web UI is this Rune bundle (packages/app, the vite
# build of 2.5.x, is gone): without it opencode serve answers 404 on every
# browser path. opencode_webbuild is the bash port of upstream's
# scripts/web.ps1; the bundle lands in target/web, where the CLI build
# below picks it up.
# The terminal.wasm guest compiles the Ghostty VT engine from Source9 with
# the distribution Zig: GHOSTTY_SOURCE_DIR points at the extracted sources
# and GHOSTTY_ZIG_SYSTEM_DIR at the pre-fetched Zig packages (Source10),
# which turns the engine build into `zig build --system` - fully offline,
# like upstream's own offline escape hatches.
export GHOSTTY_VT_CACHE_DIR="$PWD/.ghostty-cache"
%__mkdir_p ghostty-build/zig-packages
%__tar -xf %_sourcedir/ghostty-%ghostty_commit.tar -C ghostty-build
%__tar -xf %_sourcedir/ghostty-zig-packages-%ghostty_commit.tar -C ghostty-build/zig-packages
export GHOSTTY_SOURCE_DIR="$PWD/ghostty-build"
export GHOSTTY_ZIG_SYSTEM_DIR="$PWD/ghostty-build/zig-packages"
OPENCODE_WEB_FAST=1 sh %_sourcedir/%{name}_webbuild

# The desktop client itself: thin LTO with four codegen units (the
# release-thin profile upstream ships its stable builds with; the fat-LTO
# release profile needs 10 GB and 25-60 minutes for one rustc invocation).
cargo build --locked -p opencode-desktop --profile release-thin
cd ../..

cd packages/cli
# OPENCODE_TARGET builds exactly one target: the plain flavour for the
# architecture. For that target bun embeds the running bun itself as the
# runtime and fetches nothing - and the distribution bun on x86_64 is an
# x86-64-v2 (baseline) build, so the single binary the package ships runs on
# any CPU. --skip-install uses the committed dependency tree. The script
# also embeds the browser bundle built above (packages/desktop/target/web,
# brotli-compressed): that is what opencode serve serves in the browser, and
# since 2.x the server has no proxy to the upstream web app to fall back
# on.
OPENCODE_TARGET=%cli_target bun ./script/build.ts --skip-install
cd ../..

#
# Shell completions.
#

# The CLI carries a global --completions flag (provided by effect/cli): it
# renders static completion scripts for bash, zsh and fish from the command
# tree of this very binary, so the shipped files always match the packaged
# commands. bash-completion looks the command name up directly, zsh wants the
# file named after its completion function (_<name>), fish takes <name>.fish
# in its vendor directory.
packages/cli/dist/%cli_dist/bin/%name --completions bash > %name.bash
packages/cli/dist/%cli_dist/bin/%name --completions zsh > _%name
packages/cli/dist/%cli_dist/bin/%name --completions fish > %name.fish

%install
# CLI.
%__install -Dpm 0755 packages/cli/dist/%cli_dist/bin/%name \
    %buildroot%_bindir/%name

# The opencode-pty daemon (PersistentPty). Upstream builds it from
# packages/process-daemon and publishes per-platform binaries as the
# @opencode/pty-linux-* npm packages; the build embeds one into the CLI
# (bun.lock pins the version and the vendor tree carries the bytes) and the
# CLI unpacks it into ~/.cache/opencode/bin on first use. Ship the same
# binary in the package instead: Patch9 makes the CLI prefer the PATH copy,
# so nothing lands in the user's home and rpm -V covers the executable.
# Source1 unpacks the vendor tree over the source root, hence the path.
%__install -Dpm 0755 \
    node_modules/.bun/@opencode+pty-linux-%node_arch-gnu@*/node_modules/@opencode/pty-linux-%node_arch-gnu/bin/opencode-pty \
    %buildroot%_bindir/%{name}-pty

# Shell completions generated in %%build.
%__mkdir_p %buildroot%_datadir/bash-completion/completions \
           %buildroot%_datadir/zsh/site-functions \
           %buildroot%_datadir/fish/vendor_completions.d
%__install -pm 0644 %name.bash %buildroot%_datadir/bash-completion/completions/%name
%__install -pm 0644 _%name %buildroot%_datadir/zsh/site-functions/_%name
%__install -pm 0644 %name.fish %buildroot%_datadir/fish/vendor_completions.d/%name.fish

# Shared data.
%__mkdir_p %buildroot%_datadir/%name
%__cp -a tree-sitter %buildroot%_datadir/%name/tree-sitter

# Desktop client (native Rune client): one self-contained executable.
%__install -Dpm 0755 packages/desktop/target/release-thin/%name-desktop \
    %buildroot%_bindir/%name-desktop

# Desktop entry. StartupWMClass matches the Wayland app_id and X11 WM_CLASS
# the binary carries (OPENCODE_RUNE_BUNDLE_ID, set in %%build); the URL
# scheme matches OPENCODE_RUNE_URL_SCHEME, so xdg-open and browser launches
# of opencode:// links reach this client.
%__install -Dpm 0644 /dev/stdin \
    %buildroot%_datadir/applications/%name-desktop.desktop <<'EOF'
[Desktop Entry]
Type=Application
Name=OpenCode
GenericName=AI Coding Agent
Comment=Desktop client for the opencode AI coding agent
Exec=opencode-desktop %%U
Icon=opencode-desktop
Terminal=false
Categories=Development;IDE;
MimeType=x-scheme-handler/opencode;
StartupWMClass=ai.opencode.desktop
EOF

# Icons for menus and app grids, from the prod icon set the upstream
# packaging script ships (hicolor's index.theme stops at 512x512).
for size in 16 22 24 32 48 64 128 256; do
    %__install -Dpm 0644 "packages/desktop/apps/desktop/assets/icon-prod/linux/$size.png" \
        "%buildroot%_datadir/icons/hicolor/${size}x${size}/apps/%name-desktop.png"
done
%__install -Dpm 0644 packages/desktop/apps/desktop/assets/icon-prod/art-512.png \
    %buildroot%_datadir/icons/hicolor/512x512/apps/%name-desktop.png

# AppStream metadata: upstream ships none for the Rune client, this is
# written from the release notes.
%__install -Dpm 0644 /dev/stdin %buildroot%_metainfodir/%name-desktop.metainfo.xml <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<component type="desktop-application">
  <id>%name-desktop</id>
  <metadata_license>FSFAP</metadata_license>
  <project_license>MIT</project_license>
  <name>OpenCode Desktop</name>
  <summary>Desktop client for %name, the AI coding agent</summary>
  <description>
    <p>The native desktop client of the %name AI coding agent, built on the
    Rust Rune framework: sessions with the same model providers as the
    terminal client, diff review, embedded browser, and the session history
    the CLI keeps.</p>
  </description>
  <launchable type="desktop-id">%name-desktop.desktop</launchable>
  <url type="homepage">https://%name.ai</url>
  <content_rating type="oars-1.1"/>
  <releases>
    <release version="%version" date="2026-12-22">
      <description>
        <p>First native build: the Electron client is rewritten in Rust on
        Rune, with Psychoscript GUI plugins, an automations workbench, tab
        tear-out and window restore, and automatic migration of a 2.5.1
        profile.</p>
      </description>
    </release>
  </releases>
</component>
EOF

%check
%buildroot%_bindir/%name --version
test "$(%buildroot%_bindir/%name --version)" = "%name v%version"
test -d %buildroot%_datadir/%name/tree-sitter
# The daemon the CLI will resolve from PATH (Patch9): present and executable.
test -x %buildroot%_bindir/%{name}-pty
head -c 4 %buildroot%_bindir/%{name}-pty | grep -q ELF

# The completion scripts were generated from this same binary: check they
# name the command and carry the real completion definitions.
grep -q 'complete -F' %buildroot%_datadir/bash-completion/completions/%name
test "$(head -n 1 %buildroot%_datadir/zsh/site-functions/_%name)" = "#compdef %name"
grep -q "^complete -c %name " %buildroot%_datadir/fish/vendor_completions.d/%name.fish

# The desktop binary: ELF, reports its version (stamped by
# set-crate-version.sh) with the local build channel, and its stack unwinds
# - the same --unwind-check upstream's packaging runs on every build.
test -x %buildroot%_bindir/%name-desktop
head -c 4 %buildroot%_bindir/%name-desktop | grep -q ELF
test "$(%buildroot%_bindir/%name-desktop --version)" = "opencode-rune %version (local)"
%buildroot%_bindir/%name-desktop --unwind-check
# The browser bundle the CLI embeds (target/web) is not packaged; check the
# binary found the CLI from PATH by resolution order instead: nothing of the
# desktop ships under %_libexecdir anymore.

%files
%doc LICENSE README*.md CONTRIBUTING.md SECURITY.md
%_bindir/%name
%_bindir/%{name}-pty
%dir %_datadir/%name
%_datadir/%name/tree-sitter
%_datadir/bash-completion/completions/%name
%_datadir/zsh/site-functions/_%name
%_datadir/fish/vendor_completions.d/%name.fish

%files desktop
%doc packages/desktop/THIRD_PARTY_NOTICES.md
%_bindir/%name-desktop
%_datadir/applications/%name-desktop.desktop
%_datadir/icons/hicolor/*/apps/%name-desktop.png
%_metainfodir/%name-desktop.metainfo.xml

%changelog
* Mon Dec 29 2026 Nazarov Denis <nenderus@altlinux.org> 2.7.0-alt1
- Update to 2.7.0
- Code Mode takes over web fetching: the standalone webfetch tool is
  removed, fetch() gated by the webfetch permission replaces it, and the
  built-in explore agent allows execute by default
- Scripts can call allowlisted OpenCode API routes with
  fetch("opencode:///api/...") under the new opencode_api permission;
  mutating session tools and worktree_create check permissions
- Subagents wait for their background work before reporting, persistent
  servers stay up, and compaction checkpoints retain subagents and jobs
- Graduated experimental flags (subagent_join, codemode_shell_timeout,
  opencode_api, compaction_jobs, litellm_gateways); no_project replaced by
  the Desktop Home folder setting
- Normalized Git project IDs: mixed-case remotes on major hosts and
  userless SCP remotes share one project ID, sessions, saved permissions
  and artifacts move automatically
- Desktop: balanced Markdown table sizing with live reflow, nested
  subagents in the activity list, full-text session search past 400 bytes,
  rustls on aws-lc-rs for P-521 roots
- Rune framework rebuilt at 68bbb641cc

* Mon Dec 22 2026 Nazarov Denis <nenderus@altlinux.org> 2.6.7-alt1
- Update to 2.6.7
- Browser bundle (opencode serve) now ships the upstream split-wasm
  layout: the module is cut into a main chunk plus lazy chunks by the
  rune split tool (rune-cli, staged and built offline from the pinned
  Rune revision), with the split manifest and chunk loader published
  alongside the page
- Rune framework rebuilt at 591bc516d5

* Sun Dec 20 2026 Nazarov Denis <nenderus@altlinux.org> 2.6.6-alt1
- Update to 2.6.6
- Desktop: GUI plugins for web and remote servers; infinite scroll with
  windowed thumbnails in the Media panel; native KDE Wallet support in
  Linux cookie import; refined sidebar section headers and project
  grouping
- Desktop: large responsiveness pass - event-driven waits replace
  polling loops across tunnels, MCP, previews and the CEF pump; scroll,
  timeline and plugin render caching tightened
- Rune framework rebuilt at be9106a4ec

* Sun Dec 20 2026 Nazarov Denis <nenderus@altlinux.org> 2.6.5-alt1
- Update to 2.6.5
- Configurable prompt shortcuts (send, alternate-send, queue-first,
  send-in-place and newline actions); project sidebar session actions;
  full-width file previews; Gemini Helium is the default Google AI plan
  model
- Session execution continues after empty stop responses; Code Mode llm()
  calls are stateless and no longer create temporary session history
- Desktop: sidebar reworked around project grouping with pinned sessions,
  File > Quit (Ctrl+Q) on Linux, Kabyle localization, native MP4 recording
  in rune-drive; large responsiveness improvements across timelines, file
  search, model pickers and tab switching
- Rune framework rebuilt at 0e644dd1010

* Fri Dec 18 2026 Nazarov Denis <nenderus@altlinux.org> 2.6.4-alt1
- Update to 2.6.4
- GitHub Copilot image models and audio chat models with image context in
  transcription; Claude usage window survives quota errors
- Automations are editable from the Automations screen; a setting controls
  where clicked links open; dictation notices render above the mic
- Desktop accessibility: landmarks, labels and focus order across panes,
  caret browsing and screen-reader history in the timeline
- Protocol and web UI: gzip-compressed event streams, conditional GET with
  weak ETags, shared negative caches and connection pools; Web
  Notifications restored in the browser build
- Rune framework rebuilt at 0762f0724d; the web bundle compiles against
  baseline Wasm features again (runs on Chrome 114+, Firefox 112+,
  Safari 17.4+)

* Fri Dec 18 2026 Nazarov Denis <nenderus@altlinux.org> 2.6.3-alt1
- Update to 2.6.3
- The desktop client is rewritten from scratch: native Rust on the Rune
  framework (WebGPU/Vulkan with a GLES fallback) instead of Electron, with
  experimental plain-JavaScript Psychoscript GUI plugins, an automations
  workbench with live edits and timeouts, tab tear-out and window restore,
  and automatic migration of a 2.5.1 profile on first start
- Auto-compaction matches the official providers: 1M-context Claude models
  compact near 367k tokens, direct OpenAI keys cap GPT-6.1+ at the 500k
  Codex window; both are configurable
- Two levels of subagents by default (nesting 1 -> 2, general may spawn
  children); local sessions create and message other sessions directly
- Reworked sidebar and navigation (Tabs/Sidebar layouts), pinned and recent
  lists replacing the legacy Inbox view
- Web UI fixes: restored v2.5.1 web tabs and settings, the real version and
  channel shown, and lazy-loaded secondary Wasm chunks; same-origin
  credentials for reverse-proxy auth and a Firefox subagent crash fixed
- Home returns to the Desktop sidebar and titlebar, listing every project's
  sessions by day grouped by server; Settings moves onto Home
- WSL sidecar hangs on Windows fixed; on Linux the client falls back to the
  packaged CLI when staging fails

* Thu Dec 10 2026 Nazarov Denis <nenderus@altlinux.org> 2.5.1-alt1
- Update to 2.5.1
- Company sign-in identities and a LiteLLM provider with SSO sign-in and
  model discovery; experimental write-only environment secrets, a model
  preset menu, a Settings Roles page and reply media previews; the Google
  AI Ultra plan sign-in is turned on; top-level codemode calls are repaired
  against their input schema; cross-spawn bumped to 7.1.2

* Tue Dec 09 2026 Nazarov Denis <nenderus@altlinux.org> 2.5.0-alt1
- Update to 2.5.0

* Tue Dec 08 2026 Nazarov Denis <nenderus@altlinux.org> 2.4.6-alt1
- Update to 2.4.6

* Sun Dec 06 2026 Nazarov Denis <nenderus@altlinux.org> 2.4.5-alt2
- Ship the opencode-pty daemon as /usr/bin/opencode-pty and make the CLI
  prefer it over the copy embedded at build time: the embedded binary was
  unpacked into ~/.cache/opencode/bin and run from there, which left an
  rpm-foreign executable in the user's home (closes: #61781)
- Drop 'extension' and 'subprotocol' from the ws named re-export the build
  script injects: a binary compiled against a bun whose builtin ws module
  lacks them died at startup, before the server bound (closes: #61782);
  bun 1.4.2 is affected, the versions Sisyphus currently ships are not
* Sat Dec 05 2026 Nazarov Denis <nenderus@altlinux.org> 2.4.5-alt1
- Update to 2.4.5
* Thu Dec 03 2026 Nazarov Denis <nenderus@altlinux.org> 2.4.4-alt1
- Update to 2.4.4
- Plugins can answer model HTTP requests directly from the
  session.http.request hook; sessions jump by ID from the command
  palette and open via opencode://session/<id> deep links; pop-out
  settings windows with live cross-window sync and a swatch theme
  picker; each model's recommended API from models.dev is enabled by
  default; truncated shell output keeps both its start and end
  (outputPath renamed to fullOutputPath); account switcher and usage
  meters in the desktop client; 10-minute header timeouts for Gemini
  and DeepSeek

* Sun Nov 29 2026 Nazarov Denis <nenderus@altlinux.org> 2.4.3-alt1
- Update to 2.4.3
- Automations management in the desktop client (pause, resume, delete);
  11 new desktop themes with WCAG 2.2 contrast calibration; OpenMono
  becomes the default code font; agent files gain a name frontmatter field;
  built-in tools, Code Mode and MCP OAuth fixes; request bodies to
  OpenCode endpoints are gzip-compressed

* Thu Nov 26 2026 Nazarov Denis <nenderus@altlinux.org> 2.4.2-alt1
- Update to 2.4.2
- GPT-6.2 system prompt; a web fetch "always allow" now allows that site only;
  automations keep running after a failed run; sending to an archived session
  unarchives it; Esc with an empty composer takes back the last message

* Tue Nov 24 2026 Nazarov Denis <nenderus@altlinux.org> 2.4.1-alt2
- Allow installing and updating plugins at run time: move the no-runtime-npm-install
  refusal from the shared install path to the two provider SDK call sites,
  which now fail with an error naming the escape hatch;
  OPENCODE_ALLOW_NPM_INSTALL=1 still restores upstream behaviour everywhere

* Mon Nov 23 2026 Nazarov Denis <nenderus@altlinux.org> 2.4.1-alt1
- Update to 2.4.1
- Drop the desktop updater gate: upstream now disables the updater itself
  when the feed file (app-update.yml) is absent, which is always the case in
  the app directory assembled without electron-builder

* Wed Nov 18 2026 Nazarov Denis <nenderus@altlinux.org> 2.3.2-alt1
- Update to 2.3.2

* Fri Nov 13 2026 Nazarov Denis <nenderus@altlinux.org> 2.3.0-alt1
- Update to 2.3.0
- Stop staging a copy of the CLI binary into the user data directory: the
  desktop client runs the packaged CLI in place, and the staged copies older
  releases left behind are cleaned up

* Thu Nov 12 2026 Nazarov Denis <nenderus@altlinux.org> 2.2.7-alt2
- Embed the web UI into the binary: since 2.x the server has no proxy to the
  upstream web app, and without the embedded assets opencode serve answered
  404 on every browser path (closes: 61440)

* Tue Nov 10 2026 Nazarov Denis <nenderus@altlinux.org> 2.2.7-alt1
- Update to 2.2.7
- Add bash, zsh and fish shell completions (generated by the CLI itself)

* Sat Nov 07 2026 Nazarov Denis <nenderus@altlinux.org> 2.2.6-alt1
- Update to 2.2.6

* Sat Oct 31 2026 Nazarov Denis <nenderus@altlinux.org> 2.2.5-alt1
- Update to 2.2.5

* Fri Oct 30 2026 Nazarov Denis <nenderus@altlinux.org> 2.2.4-alt1
- Update to 2.2.4

* Fri Oct 30 2026 Nazarov Denis <nenderus@altlinux.org> 2.2.3-alt1
- Update to 2.2.3

* Thu Oct 29 2026 Nazarov Denis <nenderus@altlinux.org> 2.2.2-alt1
- Update to 2.2.2

* Thu Oct 29 2026 Nazarov Denis <nenderus@altlinux.org> 2.2.1-alt1
- Update to 2.2.1
- Fold opencode-common into the main package: the tree-sitter grammars are
  read only by the terminal client, and the desktop client depends on the
  CLI binary anyway
- Launch the desktop client with --ozone-platform-hint=auto: this electron
  ignores ELECTRON_OZONE_PLATFORM_HINT and otherwise exits on a Wayland
  session where no X server is reachable

* Tue Oct 27 2026 Nazarov Denis <nenderus@altlinux.org> 2.2.0-alt1
- Update to 2.2.0

* Sat Oct 24 2026 Nazarov Denis <nenderus@altlinux.org> 1.19.4-alt2
- Backport upstream fix for the window not showing up in a Wayland session
  (closes: 61196)

* Thu Oct 22 2026 Nazarov Denis <nenderus@altlinux.org> 1.19.4-alt1
- Update to 1.19.4

* Fri Oct 16 2026 Nazarov Denis <nenderus@altlinux.org> 1.19.3-alt1
- Update to 1.19.3

* Fri Oct 16 2026 Nazarov Denis <nenderus@altlinux.org> 1.19.2-alt1
- Update to 1.19.2

* Sun Oct 11 2026 Nazarov Denis <nenderus@altlinux.org> 1.19.0-alt1
- Update to 1.19.0

* Wed Oct 07 2026 Nazarov Denis <nenderus@altlinux.org> 1.18.35-alt1
- Update to 1.18.35

* Mon Oct 05 2026 Nazarov Denis <nenderus@altlinux.org> 1.18.34-alt2
- Add opencode-desktop subpackage built from the same sources; split the
  shared tree-sitter grammars and tools into opencode-common

* Thu Oct 01 2026 Nazarov Denis <nenderus@altlinux.org> 1.18.34-alt1
- Update to 1.18.34

* Mon Sep 28 2026 Nazarov Denis <nenderus@altlinux.org> 1.18.33-alt1
- Update to 1.18.33

* Thu Sep 24 2026 Nazarov Denis <nenderus@altlinux.org> 1.18.32-alt1
- Initial build
