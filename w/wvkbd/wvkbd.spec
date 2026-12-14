Name: wvkbd
Version: 0.21.1
Release: alt1

Summary: On-screen keyboard for wlroots
License: GPLv3
Group: Graphical desktop/Other
Url: https://github.com/jjsullivan5196/wvkbd

Source: %name-%version.tar

BuildRequires: scdoc
BuildRequires: pkgconfig(pangocairo)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(xkbcommon)

%description
This project aims to deliver a minimal but practically usable
implementation of a wlroots on-screen keyboard in legible C.

%prep
%setup
sed -ri '/^VERSION/ s,=.+$,= %version-%release\\\\n,' config.mk

%build
make OPTFLAGS="%optflags"

%install
install -pm0755 -D wvkbd-mobintl %buildroot%_bindir/wvkbd
install -pm0644 -D wvkbd.1 %buildroot%_man1dir/wvkbd.1

%files
%doc LICENSE README.md
%_bindir/wvkbd
%_man1dir/wvkbd.1*

%changelog
* Mon Dec 14 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.21.1-alt1
- 0.21.1 released

* Thu Oct 29 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.21-alt1
- 0.21 released

* Mon Jul 27 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.20-alt1
- 0.20 released

* Mon Feb 09 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.19.4-alt1
- 0.19.4 released

* Fri Jan 23 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.19.2-alt1
- 0.19.2 released

* Thu Jan 22 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.19-alt1
- 0.19 released

* Mon Sep 01 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 0.18-alt1
- 0.18 released

* Mon Jun 23 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 0.17-alt1
- 0.17 released

* Tue Nov 26 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 0.16-alt1
- 0.16 released

* Mon May 06 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 0.15-alt1
- 0.15 released

* Mon Mar 04 2024 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.14.4-alt1
- 0.14.4 released

* Wed Nov 08 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.14.3-alt1
- 0.14.3 released

* Tue Sep 26 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.14.1-alt1
- 0.14.1 released

* Thu Nov 17 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.12-alt1
- 0.12 released

* Mon Oct 10 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.11-alt1
- 0.11 released

* Fri Aug 26 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.10-alt1
- 0.10 released

* Wed Jul 27 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.9-alt1
- 0.9 released

* Mon Jun 20 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.8.2-alt1
- 0.8.2 released

* Fri Apr 22 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.7-alt1
- initial
