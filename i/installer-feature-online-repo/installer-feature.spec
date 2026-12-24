Name:    installer-feature-online-repo
Version: 0.22
Release: alt1

Summary: Make online repositories available
License: GPL
Group:   System/Configuration/Other

Url:     http://www.altlinux.org/Installer/beans
Source:  %name-%version.tar
Packager: Andrey Cherepanov <cas@altlinux.org>

BuildArch: noarch

%description
Make online repositories available

%prep
%setup

%install
%define hookdir %_datadir/install2/postinstall.d
mkdir -p %buildroot%hookdir
install -pm755 *.sh %buildroot%hookdir/

%files
%hookdir/*

%changelog
* Thu Dec 24 2026 Anton Midyukov <antohami@altlinux.org> 0.22-alt1
- Disable enabled repositories before adding.
- Switch to https.

* Mon Apr 28 2025 Michael Shigorin <mike@altlinux.org> 0.21-alt1
- Add e2k repo support

* Sat Dec 21 2024 Anton Midyukov <antohami@altlinux.org> 0.20-alt1
- Revert "no public repos for e2k for now, unfortunately"

* Wed Mar 23 2022 Anton Midyukov <antohami@altlinux.org> 0.19-alt1
- Change default update source to alt mirror.

* Mon Dec 23 2019 Michael Shigorin <mike@altlinux.org> 0.18-alt1
- No public repos for e2k for now, unfortunately.

* Tue Jun 04 2019 Andrey Cherepanov <cas@altlinux.org> 0.17-alt1
- Change default update source to yandex mirror.

* Mon Apr 18 2016 Michael Shigorin <mike@altlinux.org> 0.16-alt1
- Adapt for p8/branch (improved repository URI scheme)

* Sat Apr 11 2015 Andrey Cherepanov <cas@altlinux.org> 0.15-alt1
- Disable message show

* Tue Jun 10 2014 Andrey Cherepanov <cas@altlinux.org> 0.14-alt1
- Enable online repositories even Internet is unavailable

* Tue Dec 11 2012 Andrey Cherepanov <cas@altlinux.org> 0.13-alt1
- Increase level from 80 to 99 because cdrom source is added at 90 level
- Do not show sources at script execution

* Sat Jun 02 2012 Sergey V Turchin <zerg@altlinux.org> 0.12-alt1
- turn off cdrom repository and mountpoint when turn on online repo

* Thu May 10 2012 Andrey Cherepanov <cas@altlinux.org> 0.6-alt1
- Change arepo repository name

* Fri Nov 25 2011 Andrey Cherepanov <cas@altlinux.org> 0.5-alt1
- Fix process empty item on i586 architecture

* Tue Aug 23 2011 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.4-alt1
- Fix fail on i586 (thanks cas@)

* Mon May 23 2011 Andrey Cherepanov <cas@altlinux.org> 0.3-alt1
- Support x86_32 repository

* Fri Oct 22 2010 Andrey Cherepanov <cas@altlinux.org> 0.2-alt1
- use curl instead chrooted ping for network availability
- use http:// instead of ftp:// sources because somebody have passive mode

* Tue Feb 09 2010 Andrey Cherepanov <cas@altlinux.org> 0.1-alt2
- fix hook directory 
- fix network detection

* Wed Feb 03 2010 Andrey Cherepanov <cas@altlinux.org> 0.1-alt1
- initial version

