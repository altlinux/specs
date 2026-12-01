Name: noweb
Version: 2.13
Release: alt1

Summary: A simple and extensible literate programming tool

License: BSD-2-Clause
Group: Development/Other
URL: https://github.com/nrnrnr/noweb
# Source-url: https://github.com/nrnrnr/noweb/archive/refs/tags/v2_13.tar.gz
Source: %name-%version.tar
# Debian 2.13-2: staged installation, install patch cleanup, TeX UTF-8.
# https://sources.debian.org/src/noweb/2.13-2/debian/patches/
Patch0: noweb-debian-install.patch
Patch1: noweb-debian-install-cleanup.patch
Patch2: noweb-debian-utf8.patch
Patch3: noweb-awk-destdir.patch
Patch4: noweb-perl-shebang.patch

BuildRequires: gcc gawk

%description
noweb is a simple, extensible, language-independent literate programming
system. The notangle command extracts source code from named chunks, while
noweave produces documentation in TeX, LaTeX or HTML format.
This package uses the GNU awk implementation of the noweb pipeline.

%prep
%setup
%patch0 -p1
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
cd src
./awkname gawk
# Bootstrap from the generated text sources shipped by upstream.
make boot

%build
%make_build -C src LIBSRC=awk CFLAGS="%optflags"

%install
make -C src DESTDIR=%buildroot LIBSRC=awk \
    BIN=%_bindir LIB=%_libexecdir/%name LIBNAME=%_libexecdir/%name \
    MAN=%_mandir TEXINPUTS=%_datadir/texmf/tex/generic/%name \
    install-code install-man install-tex

%files
%doc README CHANGES COPYRIGHT LICENSE src/FAQ
%_bindir/*
%_libexecdir/%name/
%_mandir/man1/*
%_mandir/man7/*
%dir %_datadir/texmf
%dir %_datadir/texmf/tex
%dir %_datadir/texmf/tex/generic
%_datadir/texmf/tex/generic/%name/

%changelog
* Sun Nov 29 2026 Vitaly Lipatov <lav@altlinux.ru> 2.13-alt1
- initial build for Sisyphus (closes: #30596)

