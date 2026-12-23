%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1

%define bash_completionsdir %_datadir/bash-completion/completions
%define fish_completionsdir %_datadir/fish/vendor_completions.d
%define zsh_completionsdir %_datadir/zsh/site-functions

Name: codewhale
Version: 0.10.6
Release: alt1

Summary: Open-source coding agent for your terminal
License: MIT
Group: Development/Tools
Url: https://codewhale.net/en
Vcs: https://github.com/Hmbown/CodeWhale

# Old architectures run out of memory during building (link-time).
# NOTE: there are few ways to fix that, but it is better to drop
#       support of 32-bit architectures at all.
ExcludeArch: %ix86

Source0: %name-%version.tar
Source1: %name-%version-vendor.tar
Source2: cargo-config.toml
Patch0: %name-%version-alt.patch

BuildRequires: rust-cargo
BuildRequires: libdbus-devel

%description
Codewhale is an open-source agent that reads your project, edits files, runs
commands, and checks its work using a hosted or local model you choose. Start
with one task in your terminal. For a larger job, give parts of the work to
agents with different models and roles.

%prep
%setup -a1
%autopatch -p1
[ -d .cargo ] || mkdir .cargo
cat %_sourcedir/cargo-config.toml >> .cargo/config.toml

%build
export CARGO_PROFILE_RELEASE_LTO=thin
export CARGO_PROFILE_RELEASE_OPT_LEVEL=3
export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=1
export CARGO_PROFILE_RELEASE_DEBUG=true
export CARGO_PROFILE_RELEASE_STRIP=none
cargo build %_smp_mflags --release --offline

%install
install -vpD -m0755 target/release/codewhale -t %buildroot%_bindir

mkdir -p %buildroot%bash_completionsdir
mkdir -p %buildroot%fish_completionsdir
mkdir -p %buildroot%zsh_completionsdir

%buildroot%_bindir/codewhale completions bash > %buildroot%bash_completionsdir/codewhale
%buildroot%_bindir/codewhale completions fish > %buildroot%fish_completionsdir/codewhale.fish
%buildroot%_bindir/codewhale completions zsh > %buildroot%zsh_completionsdir/_codewhale

%files
%_bindir/codewhale
%bash_completionsdir/codewhale
%fish_completionsdir/codewhale.fish
%zsh_completionsdir/_codewhale

%changelog
* Wed Dec 23 2026 Anton Zhukharev <ancieg@altlinux.org> 0.10.6-alt1
- Updated to 0.10.6.

* Fri Dec 11 2026 Anton Zhukharev <ancieg@altlinux.org> 0.10.5-alt1
- Updated to 0.10.5.

* Mon Dec 07 2026 Anton Zhukharev <ancieg@altlinux.org> 0.10.4-alt1
- Updated to 0.10.4.

* Thu Nov 05 2026 Anton Zhukharev <ancieg@altlinux.org> 0.10.2-alt1
- Updated to 0.10.2.

* Wed Sep 23 2026 Anton Zhukharev <ancieg@altlinux.org> 0.10.0-alt1
- Updated to 0.10.0.

* Mon Sep 14 2026 Anton Zhukharev <ancieg@altlinux.org> 0.9.13-alt1
- Updated to 0.9.13.

* Sat Sep 12 2026 Anton Zhukharev <ancieg@altlinux.org> 0.9.12-alt2
- Updated description
- Stopped packaging docs.
- Removed old providement and obsoletion.
- Optimized and shrinked main executable.

* Tue Sep 08 2026 Anton Zhukharev <ancieg@altlinux.org> 0.9.12-alt1
- Updated to 0.9.12.

* Wed Aug 19 2026 Anton Zhukharev <ancieg@altlinux.org> 0.9.9-alt2
- Built from release v0.9.9.

* Tue Aug 18 2026 Anton Zhukharev <ancieg@altlinux.org> 0.9.9-alt1
- Updated to 0.9.9.

* Thu Aug 13 2026 Anton Zhukharev <ancieg@altlinux.org> 0.9.7-alt1
- Updated to 0.9.7.

* Fri Jul 31 2026 Anton Zhukharev <ancieg@altlinux.org> 0.9.2-alt1
- Updated to 0.9.2.

* Wed Jul 22 2026 Anton Zhukharev <ancieg@altlinux.org> 0.9.1-alt1
- Updated to 0.9.1.

* Tue Jul 07 2026 Anton Zhukharev <ancieg@altlinux.org> 0.8.67-alt1
- Updated to 0.8.67.

* Wed Jul 01 2026 Anton Zhukharev <ancieg@altlinux.org> 0.8.66-alt1
- Updated to 0.8.66.

* Wed Jun 24 2026 Anton Zhukharev <ancieg@altlinux.org> 0.8.64-alt1
- Updated to 0.8.64.
- Dropped /usr/bin/codewhale-app-server.

* Mon Jun 15 2026 Anton Zhukharev <ancieg@altlinux.org> 0.8.60-alt1
- Updated to 0.8.60.

* Wed Jun 03 2026 Anton Zhukharev <ancieg@altlinux.org> 0.8.52-alt1
- Updated to 0.8.52.
- Stopped building for i586 machines.

* Tue Jun 02 2026 Anton Zhukharev <ancieg@altlinux.org> 0.8.50-alt1
- Updated to 0.8.50.

* Mon Jun 01 2026 Anton Zhukharev <ancieg@altlinux.org> 0.8.48-alt1
- Updated to 0.8.48.

* Wed May 27 2026 Anton Zhukharev <ancieg@altlinux.org> 0.8.47-alt1
- Updated to 0.8.47.
- Packaged shell completions for bash, fish and zsh.

* Tue May 26 2026 Anton Zhukharev <ancieg@altlinux.org> 0.8.45-alt1
- Updated to 0.8.45.

* Mon May 25 2026 Anton Zhukharev <ancieg@altlinux.org> 0.8.44-alt1
- Updated to 0.8.44.
- Rebranded from DeepSeek-TUI to CodeWhale.

* Fri May 22 2026 Anton Zhukharev <ancieg@altlinux.org> 0.8.40-alt1
- Updated to 0.8.40.

* Sat May 16 2026 Anton Zhukharev <ancieg@altlinux.org> 0.8.37-alt1
- Updated to 0.8.37.

* Thu May 14 2026 Anton Zhukharev <ancieg@altlinux.org> 0.8.34-alt1
- Updated to 0.8.34.

* Wed May 13 2026 Anton Zhukharev <ancieg@altlinux.org> 0.8.32-alt1
- Updated to 0.8.32.

* Mon May 11 2026 Anton Zhukharev <ancieg@altlinux.org> 0.8.29-alt1
- Updated to 0.8.29.

* Fri May 08 2026 Anton Zhukharev <ancieg@altlinux.org> 0.8.20-alt1
- Updated to 0.8.20.

* Thu May 07 2026 Anton Zhukharev <ancieg@altlinux.org> 0.8.17-alt1
- Updated to 0.8.17.

* Thu May 07 2026 Anton Zhukharev <ancieg@altlinux.org> 0.8.16-alt1
- Packaged for ALT Sisyphus.
