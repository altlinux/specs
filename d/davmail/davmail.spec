%define _enable_debug_packages %nil
%define debug_package %nil
%define java_version java

Name:     davmail
Version:  7.2.0
Release:  alt1
Summary:  POP/IMAP/SMTP/Caldav/Carddav/LDAP gateway for Microsoft Exchange
URL:      http://davmail.sourceforge.net/
Group:    Networking/Other
License:  GPL-2.0+


Source0:  %name-%version.tar
Source1:  %name.desktop

Patch1: davmail-alt-disable-download-jre.patch
Patch2: 0001-disable-update-check.patch
BuildArch: noarch

Requires: %java_version
Requires: javapackages-tools

Provides: davmail6 = %EVR
Obsoletes: davmail6 < %EVR

BuildRequires: %{java_version}-devel /proc
BuildRequires: ant
BuildRequires: desktop-file-utils 
BuildRequires: xml-commons-apis
#BuildRequires: openjfx-devel

%description
DavMail is a POP/IMAP/SMTP/Caldav/Carddav/LDAP Exchange gateway allowing
users to use any mail/calendar client with an Exchange server, even from
the internet or behind a firewall through Outlook Web Access. DavMail
now includes an LDAP gateway to Exchange global address book and user
personal contacts to allow recipient address completion in mail compose
window and full calendar support with attendees free/busy display.

%prep
%setup
%patch1 -p1
%patch2 -p1

%build
sed -i '/class-path/I d' build.xml
ANT_OPTS="-Dfile.encoding=UTF-8" ant

%install
install -p -Dm755 src/bin/%name %buildroot%_bindir/%name
install -p -Dm644 %SOURCE1 %buildroot%_desktopdir/%name.desktop
install -p -Dm644 src/java/tray2.png %buildroot%_datadir/icons/hicolor/16x16/apps/%name.png
install -p -Dm644 src/java/tray32.png %buildroot%_datadir/icons/hicolor/32x32/apps/%name.png
install -p -Dm644 src/java/tray48.png %buildroot%_datadir/icons/hicolor/48x48/apps/%name.png

rm -f dist/lib/*win32*.jar
mkdir -p %buildroot%_datadir/%name/lib/
install -p -m664 dist/lib/*.jar %buildroot%_datadir/%name/lib/
rm -f dist/lib/*x86*.jar
install -p -m664 dist/lib/* %buildroot%_datadir/%name/lib/
install -p -m664 dist/*.jar %buildroot%_datadir/%name/
install -p -Dm644 src/etc/%name.properties %buildroot%_sysconfdir/%name/%name.properties

sed -i 's/\r//' releaseguide.txt

%files
%doc releaseguide.txt
%_sysconfdir/%name/
%_bindir/%name
%_datadir/%name/
%_desktopdir/%name.desktop
%_iconsdir/hicolor/*/apps/%name.png

%changelog
* Sun Dec 13 2026 Andrey Cherepanov <cas@altlinux.org> 7.2.0-alt1
- New version.

* Sat Oct 17 2026 Andrey Cherepanov <cas@altlinux.org> 7.1.0-alt1
- New version.

* Sun Sep 20 2026 Andrey Cherepanov <cas@altlinux.org> 7.0.0-alt1
- New version.

* Wed Jul 01 2026 Andrey Cherepanov <cas@altlinux.org> 6.8.1-alt1
- New version.

* Sat Jun 13 2026 Andrey Cherepanov <cas@altlinux.org> 6.8.0-alt1
- New version.

* Sat May 02 2026 Andrey Cherepanov <cas@altlinux.org> 6.7.0-alt1
- New version.

* Mon Apr 13 2026 Andrey Cherepanov <cas@altlinux.org> 6.6.0-alt1
- New version.

* Fri Mar 13 2026 Evgeniy Serov <scala@altlinux.org> 6.5.1-alt2
- Disabled update check.

* Thu Oct 30 2025 Andrey Cherepanov <cas@altlinux.org> 6.5.1-alt1
- New version.

* Fri Oct 24 2025 Andrey Cherepanov <cas@altlinux.org> 6.5.0-alt1
- New version.

* Mon Sep 01 2025 Andrey Cherepanov <cas@altlinux.org> 6.4.0-alt1
- New version.

* Fri Feb 28 2025 Andrey Cherepanov <cas@altlinux.org> 6.3.0-alt1
- New version.

* Mon Apr 29 2024 Alexey Sheplyakov <asheplyakov@altlinux.org> 6.2.2-alt1.1
- NMU: convert to noarch package, build on all architectures.

* Thu Apr 25 2024 Andrey Cherepanov <cas@altlinux.org> 6.2.2-alt1
- New version.

* Sun Jan 28 2024 Andrey Cherepanov <cas@altlinux.org> 6.2.1-alt1
- New version.

* Sat Nov 11 2023 Andrey Cherepanov <cas@altlinux.org> 6.2.0-alt1
- New version.

* Sun Mar 26 2023 Andrey Cherepanov <cas@altlinux.org> 6.1.0-alt1
- New version.

* Mon Mar 28 2022 Andrey Cherepanov <cas@altlinux.org> 6.0.1-alt1
- New version.

* Sun Aug 15 2021 Vitaly Lipatov <lav@altlinux.ru> 6.0.0-alt3
- NMU: drop unused require swig

* Tue Jul 27 2021 Andrey Cherepanov <cas@altlinux.org> 6.0.0-alt2
- Rename to davmail.

* Mon Jul 26 2021 Andrey Cherepanov <cas@altlinux.org> 6.0.0-alt1
- New version with package name davmail6 (ALT #40576).
- Build only for x86_64.

* Fri Nov 27 2020 Andrey Cherepanov <cas@altlinux.org> 5.5.1-alt2
- Build with java-9-openjdk.

* Sun Jun 14 2020 Andrey Cherepanov <cas@altlinux.org> 5.5.1-alt1
- New version.

* Thu Apr 16 2020 Andrey Cherepanov <cas@altlinux.org> 5.5.0-alt1
- New version.

* Mon Dec 02 2019 Andrey Cherepanov <cas@altlinux.org> 5.4.0-alt1
- New version.

* Mon Sep 16 2019 Andrey Cherepanov <cas@altlinux.org> 5.3.1-alt1
- New version.

* Wed Aug 07 2019 Andrey Cherepanov <cas@altlinux.org> 5.3.0-alt1
- New version.

* Mon Apr 08 2019 Andrey Cherepanov <cas@altlinux.org> 5.2.0-alt1
- New version.

* Mon Jan 28 2019 Andrey Cherepanov <cas@altlinux.org> 5.1.0-alt1
- New version.

* Thu Dec 13 2018 Andrey Cherepanov <cas@altlinux.org> 5.0.0-alt1
- New version.

* Thu Oct 18 2018 Andrey Cherepanov <cas@altlinux.org> 4.9.0-alt1
- New version.

* Tue Jul 24 2018 Andrey Cherepanov <cas@altlinux.org> 4.8.5-alt1.1
- Rebuild with new Ruby autorequirements.

* Wed Apr 25 2018 Andrey Cherepanov <cas@altlinux.org> 4.8.5-alt1
- New version.

* Mon Apr 09 2018 Andrey Cherepanov <cas@altlinux.org> 4.8.4-alt1
- New version.
- Spec cleanup.

* Wed Apr 04 2018 Andrey Cherepanov <cas@altlinux.org> 4.8.3-alt2
- Increase release number for correct update from Autoimports.

* Tue Apr 03 2018 Andrey Cherepanov <cas@altlinux.org> 4.8.3-alt1
- Build from Autoimports to Sisyphus (ALT #34759).

* Sun Mar 18 2018 Igor Vlasenko <viy@altlinux.ru> 4.8.3-alt1_1
- new version

