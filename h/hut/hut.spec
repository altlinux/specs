Name: hut
Version: 0.9.0
Release: alt1
Source: %name-%version.tar.gz
# VERSION=0.6.0; git archive --prefix=hut-$VERSION/ v$VERSION -o ~/tmp/hut-$VERSION.tar.gz
# gear-update ~/tmp/hut-$VERSION.tar.gz hut
# go mod vendor
Source1: vendor.tar
Group: Other
Summary: A CLI tool for sr.ht
License: AGPL-3.0-only
# URL:            https://sr.ht/~emersion/hut/
Url: https://git.sr.ht/~xenrox/hut

# Automatically added by buildreq on Tue May 17 2022
# optimized out: golang-src libgpg-error python3-base sh4
BuildRequires: golang python3 scdoc

%description
A CLI tool for sr.ht.

Run hut init to get started. Read the man page to learn about all commands.

%prep
%setup -a1

%build
%make_build PREFIX=%prefix

%install
%makeinstall_std PREFIX=%prefix

%files
%doc README.md
%_bindir/*
%_datadir/bash-completion/completions/hut
%_datadir/fish/vendor_completions.d/hut.fish
%_datadir/zsh/site-functions/_hut
%_man1dir/*

%changelog
* Fri Dec 25 2026 Fr. Br. George <george@altlinux.org> 0.9.0-alt1
- Autobuild version bump to 0.9.0

* Sun Aug 30 2026 Fr. Br. George <george@altlinux.org> 0.8.0-alt1
- Autobuild version bump to 0.8.0

* Thu Jun 19 2025 Fr. Br. George <george@altlinux.org> 0.7.0-alt1
- Version up to 0.7.0; update vendor tree

* Sat Sep 21 2024 Fr. Br. George <george@altlinux.org> 0.6.0-alt1
- Version up; update vendor tree

* Sun Mar 31 2024 Fr. Br. George <george@altlinux.ru> 0.4.0-alt1
- Version up; update vendor tree

* Mon Jun 05 2023 Fr. Br. George <george@altlinux.ru> 0.3.0-alt1
- Version up; update vendor tree

* Tue May 17 2022 Fr. Br. George <george@altlinux.org> 0.1.0-alt1
- Initial build for ALT
