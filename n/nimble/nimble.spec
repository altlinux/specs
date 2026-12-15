Name: nimble
Version: 0.28.1
Release: alt1
License: BSD-3-Clause AND MIT AND Apache-2.0
Group: Development/Other
URL: https://github.com/nim-lang/nimble
Summary: A package manager for the Nim programming language

Source: %name-%version.tar
Patch0: nimble-alt-compiler-compat.patch
BuildRequires: nim = 2.4.0 /proc
BuildRequires: gcc
Requires: /usr/bin/nim
Requires: /usr/bin/git

%description
Nimble is the default package manager for the Nim programming language.

%prep
%setup
%patch0 -p1

%build
nim c -d:git_revision_override=%{version} src/nimble.nim

%install
install -D src/nimble %buildroot/%_bindir/nimble
install -D nimble.bash-completion %buildroot%_datadir/bash-completion/completions/nimble
install -D nimble.zsh-completion %buildroot%_datadir/zsh/site-functions/_nimble

%files
%doc *.markdown nimble.nimble
%_bindir/*
%_datadir/bash-completion/completions/*
%_datadir/zsh/site-functions/*

%changelog
* Tue Dec 15 2026 Vitaly Lipatov <lav@altlinux.ru> 0.28.1-alt1
- New version 0.28.1

* Wed Dec 09 2026 Vitaly Lipatov <lav@altlinux.ru> 0.28.0-alt1
- New version (0.28.0) via gear-uupdate
- Work around missing compiler-private nimblecmd in ALT
- Updated BuildRequires: nim and gcc (replaces nim-lang).

* Mon Jun 05 2023 Fr. Br. George <george@altlinux.org> 0.14.2-alt1
- Autobuild version bump to 0.14.2

* Mon Jun 05 2023 Fr. Br. George <george@altlinux.ru> 0.14.1-alt1
- Initial build for ALT
