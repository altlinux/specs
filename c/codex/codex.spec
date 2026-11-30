# SPDX-License-Identifier: GPL-2.0-only
%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1
%set_verify_elf_method strict,lint=relaxed,lfs=relaxed

Name: codex
Version: 0.172.0
Release: alt1
Summary: Lightweight coding agent that runs in terminal
License: Apache-2.0
Group: Development/Other
Url: https://github.com/openai/codex
Vcs: https://github.com/openai/codex.git
Requires: bubblewrap
Requires: git-core
Requires: ripgrep

ExcludeArch: %ix86

Source: %name-%version.tar
Source1: %name-%version-vendor.tar
Source2: README.alt
Patch1: %name-%version-%release.patch
BuildRequires: help2man
BuildRequires: openssl-devel
BuildRequires: rust-cargo
BuildRequires: libcap-devel
BuildRequires: protobuf-compiler
# Code Mode runs in the codex-code-mode-host helper, which embeds V8. V8 is
# built from the vendored sources (V8_FROM_SOURCE):
# gn/ninja drive that build, clang compiles it, libclang is used by bindgen and
# python3 runs the V8 build scripts.
BuildRequires: gn
BuildRequires: ninja-build
BuildRequires: clang
BuildRequires: clang-devel
BuildRequires: lld
BuildRequires: llvm
BuildRequires: python3

%description
Codex CLI is a coding agent from OpenAI that runs locally on your computer.

%prep
%setup -a1
%patch1 -p1
# .gear/ is excluded from the source tarball/diff, so bring the ALT readme in.
cp -p %SOURCE2 README.alt
set -C
cat >> .cargo/config.toml <<EOF
[term]
verbose = true
quiet = false

[build]
rustflags = ["-Copt-level=3"]

[target.loongarch64-unknown-linux-gnu]
rustflags = ["-Ccode-model=medium"]

[profile.release]
debug = "none"
strip = false
lto = false
codegen-units = 16
EOF
# Disable OOB updates.
perl -0777 -pi -e 's/(pub fn get_upgrade_version\b[^{]+).*?^}/\1 { None }/sm and $x++;
	END { die unless $x }' codex-rs/tui/src/updates.rs

%build
export PROTOC=%_bindir/protoc
# Build V8 from the vendored sources rather than downloading a prebuilt blob.
# Pointing GN/NINJA/CLANG_BASE_PATH at the system tools also stops the v8 crate
# from fetching its own copies, which the offline build could not do anyway.
export V8_FROM_SOURCE=1
export GN=/usr/bin/gn
export NINJA=/usr/bin/ninja
export CLANG_BASE_PATH=%_prefix
export PYTHON=/usr/bin/python3
# glib is a Chromium build default that V8 itself does not need, the system
# clang has no Chromium plugins, and the Chromium sysroot is not used because
# we build against the system one.
export GN_ARGS="use_glib=false clang_use_chrome_plugins=false use_sysroot=false fatal_linker_warnings=false symbol_level=0"
RUST_BACKTRACE=full \
cargo build \
	--config=.cargo/vendor-config.toml \
	--manifest-path=codex-rs/Cargo.toml \
	%_smp_mflags --offline --release \
	-p codex-cli -p %name-code-mode-host -p %name-exec-server-cli

%install
%define codex_package_dir %_libexecdir/%name
install -Dpm755 %name-rs/target/release/%name %buildroot%codex_package_dir/bin/%name
install -Dpm755 %name-rs/target/release/%name-code-mode-host %buildroot%codex_package_dir/bin/%name-code-mode-host
install -Dpm755 %name-rs/target/release/%name-exec-server %buildroot%codex_package_dir/bin/%name-exec-server
cat > %buildroot%codex_package_dir/codex-package.json <<EOF
{"layoutVersion":1,"version":"%version","target":"%{_target_cpu}-unknown-linux-gnu","variant":"codex","entrypoint":"bin/codex","execServer":"bin/codex-exec-server","systemDependencies":["rg","bwrap"]}
EOF
mkdir -p %buildroot%_bindir
ln -srf %buildroot%codex_package_dir/bin/%name %buildroot%_bindir/%name
ln -srf %buildroot%codex_package_dir/bin/%name-code-mode-host %buildroot%_bindir/%name-code-mode-host
mkdir -p %buildroot%_datadir/bash-completion/completions \
	 %buildroot%_datadir/fish/vendor_completions.d \
	 %buildroot%_datadir/zsh/site-functions
%buildroot%_bindir/%name completion bash > %buildroot%_datadir/bash-completion/completions/%name
%buildroot%_bindir/%name completion fish > %buildroot%_datadir/fish/vendor_completions.d/%name.fish
%buildroot%_bindir/%name completion zsh  > %buildroot%_datadir/zsh/site-functions/_%name
mkdir -p %buildroot%_man1dir
help2man -N %buildroot%_bindir/%name > %buildroot%_man1dir/%name.1

%check
PATH=%buildroot%_bindir:$PATH
codex --version | grep -Fx '%name-cli %version'
# Test sandboxing.
! codex sandbox linux --full-auto touch a || exit 2
# bwrap: No permissions to create a new namespace, likely because the kernel
#  does not allow non-privileged user namespaces. On e.g. debian this can be
#  enabled with 'sysctl kernel.unprivileged_userns_clone=1'.

%files
%define _customdocdir %_docdir/%name
%doc CHANGELOG.md LICENSE README.md docs README.alt
%codex_package_dir
%_bindir/codex
%_bindir/codex-code-mode-host
%_datadir/bash-completion/completions/%name
%_datadir/fish/vendor_completions.d/%name.fish
%_datadir/zsh/site-functions/_%name
%_man1dir/codex.1*

%changelog
* Fri Nov 27 2026 Alexey Shabalin <shaba@altlinux.org> 0.172.0-alt1
- updated from 0.164.0 to 0.172.0
- Used the system Protocol Buffers compiler for Code Mode.
- Fixed V8 source builds with the system GN.
- Disabled Rust and V8 debug information to reduce the package size.

* Fri Oct 23 2026 Alexey Shabalin <shaba@altlinux.org> 0.164.0-alt1
- updated from 0.163.0 to 0.164.0

* Mon Oct 19 2026 Alexey Shabalin <shaba@altlinux.org> 0.163.0-alt1
- updated from 0.160.0 to 0.163.0

* Tue Oct 06 2026 Alexey Shabalin <shaba@altlinux.org> 0.160.0-alt1
- updated from 0.156.1 to 0.160.0

* Wed Sep 23 2026 Alexey Shabalin <shaba@altlinux.org> 0.156.1-alt1
- Update to rust-v0.156.1.

* Mon Sep 21 2026 Alexey Shabalin <shaba@altlinux.org> 0.155.1-alt1
- updated from 0.146.0 to 0.155.1

* Wed Aug 05 2026 Alexey Shabalin <shaba@altlinux.org> 0.146.0-alt1
- Update to rust-v0.146.0.
- Build the V8 runtime from the vendored sources instead of stubbing Code Mode
  out of the build, so Code Mode works and the downstream patches are dropped.

* Tue Jul 14 2026 Alexey Shabalin <shaba@altlinux.org> 0.144.4-alt1
- Update to rust-v0.144.4.
- Re-apply the downstream Code Mode stub (keep rusty_v8 out of the build).

* Mon Jun 29 2026 Ilya Sorochan <k0tran@altlinux.org> 0.141.0-alt3
- Fix linker error on loongarch64.

* Mon Jun 22 2026 Alexey Shabalin <shaba@altlinux.org> 0.141.0-alt2
- Rework packaging for zoryn.

* Fri Jun 19 2026 Alexey Shabalin <shaba@altlinux.org> 0.141.0-alt1
- Update to rust-v0.141.0.
- Re-apply the downstream Code Mode stub (keep rusty_v8 out of the build).

* Sat Apr 25 2026 Vitaly Chikunov <vt@altlinux.org> 0.125.0-alt1
- Update to rust-v0.125.0 (2026-04-24).

* Tue Mar 24 2026 Vitaly Chikunov <vt@altlinux.org> 0.116.0-alt1
- Update to rust-v0.116.0 (2026-03-19).

* Sat Feb 07 2026 Vitaly Chikunov <vt@altlinux.org> 0.98.0-alt1
- Update to rust-v0.98.0 (2026-02-05).

* Sun Feb 01 2026 Vitaly Chikunov <vt@altlinux.org> 0.93.0-alt1
- Update to rust-v0.93.0 (2026-01-30).

* Sat Jan 17 2026 Vitaly Chikunov <vt@altlinux.org> 0.87.0-alt1
- Update to rust-v0.87.0 (2026-01-16).

* Sat Jan 10 2026 Vitaly Chikunov <vt@altlinux.org> 0.80.0-alt1
- Update to rust-v0.80.0 (2026-01-09).

* Sun Dec 21 2025 Vitaly Chikunov <vt@altlinux.org> 0.77.0-alt1
- Update to rust-v0.77.0 (2025-12-20).
- --oss is broken, use Responses API via config (see README.alt).

* Sun Nov 23 2025 Vitaly Chikunov <vt@altlinux.org> 0.63.0-alt1
- Experimental update to rust-v0.63.0 (2025-11-21).
- The behavior of the --oss option is restored, and by default it's turned
  off. This is because --oss is Ollama-API-centric, and to use other OSS
  engines (such as llama.cpp) we need OpenAI-API mode. Also, this will allow
  users to follow how-tos more closely.

* Tue Sep 16 2025 Vitaly Chikunov <vt@altlinux.org> 0.36.0-alt1
- Experimental update to rust-v0.36.0 (2025-09-15).
- Disabled unsolicited remote version check and upgrade banner.
- Allow to disable --oss mode with --oss=false, which is required for API
  access to any models except gpt-oss via local Ollama.

* Sat Sep 06 2025 Vitaly Chikunov <vt@altlinux.org> 0.30.0-alt1
- Experimental import rust-v0.30.0 (2025-09-05).
