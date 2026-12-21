# SPDX-License-Identifier: GPL-2.0-only
%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1
%set_verify_elf_method strict,lint=relaxed,lfs=relaxed

Name: just
Version: 1.60.0
Release: alt1
Summary: Just a command runner
License: CC0-1.0
Group: Development/Other
Url: https://just.systems/
Vcs: https://github.com/casey/just

Source: %name-%version.tar
BuildRequires: rust-cargo
%{?!_without_check:%{?!_disable_check:
BuildRequires: python3
}}

%description
just is a handy way to save and run project-specific commands.

%prep
%setup

mkdir -p .cargo
cat >> .cargo/config.toml <<EOF
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"

[term]
verbose = true
quiet = false

[build]
rustflags = ["-Copt-level=3", "-Cdebuginfo=1", "--cfg=rustix_use_libc"]

[profile.release]
strip = false
EOF


%build
cargo build %_smp_mflags --offline --release
target/release/just --completions bash > just.bash
target/release/just --completions zsh  > just.zsh
target/release/just --completions fish > just.fish
target/release/just --man > just.1

%install
install -Dp target/release/just -t %buildroot%_bindir
install -Dpm0644 just.bash %buildroot%_datadir/bash-completion/completions/just
install -Dpm0644 just.zsh  %buildroot%_datadir/zsh/site-functions/_just
install -Dpm0644 just.fish %buildroot%_datadir/fish/vendor_completions.d/just.fish
install -Dpm0644 just.1 -t %buildroot%_man1dir

%check
XDG_RUNTIME_DIR="$(mktemp -d %_tmppath/just-runtime.XXXXXX)"
export XDG_RUNTIME_DIR
# `--color=never -- --color=never` does not work.
cargo test %_smp_mflags --release --offline --no-fail-fast -- --skip completions
PATH=%buildroot%_bindir:$PATH
cat > justfile <<EOF
_help:
	@just --list
version:
	just --version
EOF
just | grep -Ez '^Available recipes:\s*version\s$'
just version | grep -Fx '%name %version'

%files
%define _customdocdir %_docdir/%name
%doc LICENSE *.md examples
%_bindir/just
%_man1dir/just.1*
%_datadir/bash-completion/completions/just
%_datadir/zsh/site-functions/_just
%_datadir/fish/vendor_completions.d/just.fish

%changelog
* Mon Dec 21 2026 Mikhail Gordeev <obirvalger@altlinux.org> 1.60.0-alt1
- new version 1.60.0

* Thu Oct 29 2026 Mikhail Gordeev <obirvalger@altlinux.org> 1.59.0-alt1
- new version 1.59.0

* Sat Mar 21 2026 Vitaly Chikunov <vt@altlinux.org> 1.47.1-alt1
- Update to 1.47.1 (2026-03-16).

* Sat Jan 24 2026 Vitaly Chikunov <vt@altlinux.org> 1.46.0-alt1
- Update to 1.46.0 (2026-01-02).

* Fri Dec 12 2025 Vitaly Chikunov <vt@altlinux.org> 1.45.0-alt1
- Update to 1.45.0 (2025-12-10).

* Fri Nov 14 2025 Vitaly Chikunov <vt@altlinux.org> 1.43.1-alt1
- Update to 1.43.1 (2025-11-12).

* Sun Sep 28 2025 Vitaly Chikunov <vt@altlinux.org> 1.43.0-alt1
- Update to 1.43.0 (2025-09-27).

* Sat Jul 26 2025 Vitaly Chikunov <vt@altlinux.org> 1.42.4-alt1
- Update to 1.42.4 (2025-07-24).

* Tue Jul 01 2025 Vitaly Chikunov <vt@altlinux.org> 1.41.0-alt1
- Update to 1.41.0 (2025-07-01).

* Tue Mar 11 2025 Vitaly Chikunov <vt@altlinux.org> 1.40.0-alt1
- Update to 1.40.0 (2025-03-09).

* Thu Jan 23 2025 Vitaly Chikunov <vt@altlinux.org> 1.39.0-alt1
- Update to 1.39.0 (2025-01-22).

* Fri Nov 22 2024 Vitaly Chikunov <vt@altlinux.org> 1.37.0-alt1
- Update to 1.37.0 (2024-11-20).

* Sun Sep 01 2024 Vitaly Chikunov <vt@altlinux.org> 1.35.0-alt1
- Update to 1.35.0 (2024-08-28).

* Sat Aug 24 2024 Vitaly Chikunov <vt@altlinux.org> 1.34.0-alt1
- Update to 1.34.0 (2024-08-02).

* Tue Jul 30 2024 Vitaly Chikunov <vt@altlinux.org> 1.32.0-alt1
- Update to 1.32.0 (2024-07-18).

* Sun Jun 16 2024 Vitaly Chikunov <vt@altlinux.org> 1.29.1-alt1
- Update to 1.29.1 (2024-06-14).

* Fri Jun 07 2024 Vitaly Chikunov <vt@altlinux.org> 1.28.0-alt1
- Update to 1.28.0 (2024-06-05).

* Sun May 26 2024 Vitaly Chikunov <vt@altlinux.org> 1.27.0-alt1
- Update to 1.27.0 (2024-05-25).

* Fri May 17 2024 Ivan A. Melnikov <iv@altlinux.org> 1.26.0-alt1.1
- Drop obsolete loongarch64 fix.

* Thu May 16 2024 Vitaly Chikunov <vt@altlinux.org> 1.26.0-alt1
- Update to 1.26.0 (2024-05-14).

* Wed Mar 13 2024 Vitaly Chikunov <vt@altlinux.org> 1.25.2-alt1
- Update to 1.25.2 (2024-03-10).

* Tue Jan 16 2024 Alexey Sheplyakov <asheplyakov@altlinux.org> 1.22.1-alt2
- NMU: fixed FTBFS on LoongArch.

* Tue Jan 09 2024 Vitaly Chikunov <vt@altlinux.org> 1.22.1-alt1
- Update to 1.22.1 (2024-01-08).

* Sat Jun 10 2023 Vitaly Chikunov <vt@altlinux.org> 1.14.0-alt1
- First import 1.14.0-1-gf329046 (2023-06-10).
