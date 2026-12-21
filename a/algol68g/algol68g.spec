Name: algol68g
Version: 3.14.0
Release: alt1
Summary: Algol 68 interpreter
License: GPLv3
Group: Development/Other
Url: http://jmvdveer.home.xs4all.nl/algol.html
Packager: %packager

Source: %name-%version.tar
Patch0: %name-3.14.0-alt-absence-of-mpfr-fix.patch

# Automatically added by buildreq on Sun Aug 14 2011
# optimized out: libtinfo-devel
BuildRequires: libncurses-devel

%description
The development of Algol played an important role in establishing
computer science as an academic discipline. The Algol 68 Genie
project preserves Algol 68 out of educational as well as
scientific-historical interest, by making available Algol 68 Genie;
a recent, well-featured implementation written from scratch.
Algol 68 Genie is a practically full implementation of the language
defined by the Revised Report. The implementation is a hybrid
compiler-interpreter; units with considerable interpreter-overhead
can optionally be compiled.

%prep
%setup
%patch0 -p1

%build
autoconf
%configure
%make

%install
mkdir -p %buildroot/{%_bindir,%_docdir}
install -pm755 a68g %buildroot/%_bindir/a68g

install -pm644 AUTHORS %buildroot%_docdir/
install -pm644 NEWS %buildroot%_docdir/
install -pm644 README %buildroot%_docdir/
install -pm644 COPYING %buildroot%_docdir/
install -pm644 ChangeLog %buildroot%_docdir/

%files
%_bindir/*
%_docdir/*

%changelog
* Wed Dec 09 2026 Andrey Bergman <vkni@altlinux.org> 3.14.0-alt1
- Version update

* Sat Feb 07 2026 Andrey Bergman <vkni@altlinux.org> 3.10.10-alt1
- Version update

* Mon Jan 26 2026 Andrey Bergman <vkni@altlinux.org> 3.10.9-alt1
- Version update

* Sat Dec 13 2025 Andrey Bergman <vkni@altlinux.org> 3.10.8-alt1
- Version update

* Tue Nov 25 2025 Andrey Bergman <vkni@altlinux.org> 3.10.7-alt1
- Version update

* Tue Oct 14 2025 Andrey Bergman <vkni@altlinux.org> 3.10.3-alt1
- Version update

* Mon Sep 15 2025 Andrey Bergman <vkni@altlinux.org> 3.9.5-alt1
- Version update

* Mon Sep 01 2025 Andrey Bergman <vkni@altlinux.org> 3.8.5-alt1
- Version update

* Wed Aug 13 2025 Andrey Bergman <vkni@altlinux.org> 3.7.7-alt1
- Version update

* Sat Mar 22 2025 Andrey Bergman <vkni@altlinux.org> 3.5.14-alt1
- Version update

* Tue Feb 04 2025 Andrey Bergman <vkni@altlinux.org> 3.5.12-alt1
- Version update

* Sun Jan 05 2025 Andrey Bergman <vkni@altlinux.org> 3.5.11-alt1
- Version update

* Mon Oct 14 2024 Andrey Bergman <vkni@altlinux.org> 3.5.8-alt1
- Version update

* Tue Sep 17 2024 Andrey Bergman <vkni@altlinux.org> 3.5.5-alt1
- Version update

* Thu Jun 20 2024 Andrey Bergman <vkni@altlinux.org> 3.5.4-alt1
- Version update

* Wed Jun 05 2024 Andrey Bergman <vkni@altlinux.org> 3.5.2-alt1
- Version update

* Mon Feb 19 2024 Andrey Bergman <vkni@altlinux.org> 3.5.0-alt1
- Version update

* Tue Oct 31 2023 Andrey Bergman <vkni@altlinux.org> 3.4.4-alt1
- Version update

* Sun Sep 24 2023 Andrey Bergman <vkni@altlinux.org> 3.3.24-alt1
- Version update

* Mon Sep 11 2023 Andrey Bergman <vkni@altlinux.org> 3.3.16-alt1
- Version update

* Sun Aug 27 2023 Andrey Bergman <vkni@altlinux.org> 3.3.5-alt1
- Version update

* Wed Aug 16 2023 Andrey Bergman <vkni@altlinux.org> 3.3.0-alt1
- Version update

* Fri Jul 28 2023 Andrey Bergman <vkni@altlinux.org> 3.2.1-alt1
- Version update

* Mon Jul 10 2023 Andrey Bergman <vkni@altlinux.org> 3.2.0-alt1
- Version update

* Sun Nov 27 2022 Andrey Bergman <vkni@altlinux.org> 3.1.0-alt1
- Version update

* Sun Oct 02 2022 Andrey Bergman <vkni@altlinux.org> 3.0.8-alt1
- Version update

* Sun May 22 2022 Andrey Bergman <vkni@altlinux.org> 3.0.6-alt1
- Version update

* Mon Feb 07 2022 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 3.0.4-alt1.1
- Fixed build for Elbrus

* Thu Feb 03 2022 Andrey Bergman <vkni@altlinux.org> 3.0.4-alt1
- Version update

* Sat Jan 21 2017 Andrey Bergman <vkni@altlinux.org> 2.8.4-alt1
- Version update

* Mon Mar 21 2016 Andrey Bergman <vkni@altlinux.org> 2.8.3-alt1
- Version update

* Fri Nov 13 2015 Andrey Bergman <vkni@altlinux.org> 2.8.2-alt1
- Version update

* Sat Mar 07 2015 Andrey Bergman <vkni@altlinux.org> 2.8.1-alt1
- Version update

* Thu Oct 10 2013 Andrey Bergman <vkni@altlinux.org> 2.8-alt1
- Version update

* Sun Jun 23 2013 Andrey Bergman <vkni@altlinux.org> 2.7-alt1
- Version update

* Tue Nov 13 2012 Andrey Bergman <vkni@altlinux.org> 2.6-alt1
- Version update

* Wed Oct 24 2012 Andrey Bergman <vkni@altlinux.org> 2.5-alt1
- Version update

* Fri Jun 29 2012 Andrey Bergman <vkni@altlinux.org> 2.4.1-alt1
- Version update

* Sun Jun 10 2012 Andrey Bergman <vkni@altlinux.org> 2.4.0-alt1
- Version update

* Wed Apr 18 2012 Andrey Bergman <vkni@altlinux.org> 2.3.9-alt1
- Version update

* Wed Apr 11 2012 Andrey Bergman <vkni@altlinux.org> 2.3.8-alt1
- Version update

* Sat Mar 17 2012 Andrey Bergman <vkni@altlinux.org> 2.3.7-alt1
- Version update

* Sat Feb 25 2012 Andrey Bergman <vkni@altlinux.org> 2.3.6-alt1
- Version update

* Sun Feb 05 2012 Andrey Bergman <vkni@altlinux.org> 2.3.5-alt1
- Version update

* Tue Nov 29 2011 Andrey Bergman <vkni@altlinux.org> 2.3.4-alt1
- Version update

* Sun Oct 02 2011 Andrey Bergman <vkni@altlinux.org> 2.3.0-alt1
- Version update

* Sun Aug 14 2011 Andrey Bergman <vkni@altlinux.org> 2.2.0-alt1
- Initial release for Sisyphus.

