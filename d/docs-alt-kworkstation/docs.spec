%define variant alt-kworkstation
%define Variant ALT KWorkstation

%define _documentationdir %_defaultdocdir/documentation
%define _docsinstalldir %_defaultdocdir/%variant

Name: docs-%variant
Version: 11.5
Release: alt4

Summary: %Variant documentation
License: %fdl
Group: Documentation

Packager: ALT Docs Team <docs@packages.altlinux.org>
BuildArch: noarch

Source: %name-%version-%release.tar

Provides: docs-kworkstation = 8.0-alt1
Obsoletes: docs-kworkstation <= 8.0

BuildRequires(pre): rpm-macros-alternatives
BuildRequires(pre): rpm-build-licenses
BuildRequires: publican
BuildRequires: perl-podlators
BuildRequires: libwebp-tools

%description
%Variant documentation.

%prep
%setup -n %name-%version-%release

%build
%make_build

%install
%make_install DESTDIR=%buildroot docdir=%_docsinstalldir install
sed -i 's/src="images\/\(.*\).png"/src="images\/\1.webp"/g' %buildroot%_docsinstalldir/ru-RU/index.html
for file in %buildroot%_docsinstalldir/ru-RU/images/*.png; do cwebp $file -o %buildroot%_docsinstalldir/ru-RU/images/$(basename $file .png).webp -quiet && rm $file; done

# Set alternative to doc
mkdir -p -- %buildroot%_altdir
cat > %buildroot%_altdir/%name <<EOF
%_documentationdir	%_docsinstalldir	65
EOF

%files
%_docsinstalldir
%_altdir/%name

%changelog
* Mon Dec 21 2026 Elena Mishina <lepata@altlinux.org> 11.5-alt4
- autoinstall: fix automatic partitioning and RAID setup

* Mon Dec 21 2026 Elena Mishina <lepata@altlinux.org> 11.5-alt3
- punctuation fixes (ALT #61790, #61791)
- typo fixes (ALT #61799)
- small improvements (ALT #61792, #61794, #61795, #61796, #61797)

* Wed Dec 02 2026 Elena Mishina <lepata@altlinux.org> 11.5-alt2
- update to ALT Kworkstation 11.5RC
- typo fixes (ALT #61640, #61539, #61556, #61516, #61491)
- small improvements (ALT #61637, #61631, #61605, #61564, #61565, #61551, #61541, #61543, #61538)
- punctuation fixes (ALT #61641, #61647, #61648, #61644, #61493, #61643)
- fix install (ALT #61506, #61490, #61505, #61514, #61515, #61489, #61601)

* Mon Jun 22 2026 Elena Mishina <lepata@altlinux.org> 11.5-alt1
- update to ALT Kworkstation 11.5BETA
- typo fixes (closes #59743)

* Mon Jun 22 2026 Elena Mishina <lepata@altlinux.org> 11.4-alt2
- update to ALT Kworkstation 11.4

* Mon Jun 08 2026 Elena Mishina <lepata@altlinux.org> 11.4-alt1
- update to ALT Kworkstation 11.4BETA
- typo fixes (closes #58638, #58640)

* Mon Dec 29 2025 Elena Mishina <lepata@altlinux.org> 11.3-alt1
- update to ALT Kworkstation 11.3
- typo fixes (closes #57399, #57402)

* Mon Dec 29 2025 Elena Mishina <lepata@altlinux.org> 11.2-alt2
- update to ALT Kworkstation 11.2

* Mon Dec 01 2025 Elena Mishina <lepata@altlinux.org> 11.2-alt1
- update to ALT Kworkstation 11.2RC1
- update virtualbox (closes #57045)
- typo fixes (closes #57043)

* Sun Nov 09 2025 Elena Mishina <lepata@altlinux.org> 11.1-alt4
- update surguch, kopidel
- update screenshots
- small improvements

* Sun Aug 17 2025 Elena Mishina <lepata@altlinux.org> 11.1-alt3
- add etcnet, TPM2.0
- typo fixes

* Tue Jul 29 2025 Elena Mishina <lepata@altlinux.org> 11.1-alt2
- update to ALT Kworkstation 11.1RC2
- functional: add virtualbox

* Sun Jul 13 2025 Elena Mishina <lepata@altlinux.org> 11.1-alt1
- update to ALT Kworkstation 11.1RC1
- fix screen cups (closes #54431)

* Sat Apr 19 2025 Elena Mishina <lepata@altlinux.org> 11.0-alt4
- update to ALT Kworkstation 11.0RC3

* Wed Apr 2 2025 Elena Mishina <lepata@altlinux.org> 11.0-alt3
- update to ALT Kworkstation 11.0RC2
- whatis-alt: updated text about platform p11 (thx Anton Abramov)
- typo fixes (closes #53600)

* Thu Mar 20 2025 Elena Mishina <lepata@altlinux.org> 11.0-alt2
- typo fixes, small improvements (closes #53557, #53571, #53572, #53574)

* Thu Mar 13 2025 Elena Mishina <lepata@altlinux.org> 11.0-alt1
- update to ALT Kworkstation 11.0RC
- add alterator-kopidel, surguch
- delete synaptic

* Wed Oct 30 2024 Elena Mishina <lepata@altlinux.org> 10.4-alt4
- typo fixes, small improvements (closes #51825, #51823, #51826)
- desktop-software: add kwalletmanager

* Tue Oct 01 2024 Elena Mishina <lepata@altlinux.org> 10.4-alt3
- add alterator-usbguard, alterator-usbmount
- updated to latest public distr

* Mon Sep 23 2024 Elena Mishina <lepata@altlinux.org> 10.4-alt2
- typo fixes, small improvements (closes #51469, #51473, #51470)

* Thu Sep 05 2024 Elena Mishina <lepata@altlinux.org> 10.4-alt1
- update to ALT Kworkstation 10.4

* Tue Mar 19 2024 Elena Mishina <lepata@altlinux.org> 10.3-alt3
- update screenshots
- small improvements

* Tue Mar 05 2024 Elena Mishina <lepata@altlinux.org> 10.3-alt2
- update discover (closes #49520, #49524, #49522)
- update samba (closes #49561)
- add krfb (closes #49554)
- small improvement (closes #49461, #49462, #49480, #49466, #49469)

* Mon Feb 19 2024 Elena Mishina <lepata@altlinux.org> 10.3-alt1
- update to ALT Kworkstation 10.3

* Wed Sep 27 2023 Elena Mishina <lepata@altlinux.org> 10.2-alt10
- discover: deleted double (closes #47747)
- synaptic: fixed typos (closes #47746)
- fixed boot-disk (closes #47748)

* Tue Sep 12 2023 Elena Mishina <lepata@altlinux.org> 10.2-alt9
- small improvement (closes #47662)
- update kfind screenshots (closes #47650)
- fix discover screenshot (closes #47649)

* Tue Sep 12 2023 Elena Mishina <lepata@altlinux.org> 10.2-alt8
- fix Discover to dist upgrade

* Tue Sep 05 2023 Elena Mishina <lepata@altlinux.org> 10.2-alt7
- update screenshots
- small improvements

* Thu Aug 31 2023 Elena Mishina <lepata@altlinux.org> 10.2-alt6
- update to ALT Kworkstation 10.2RC2

* Tue Aug 15 2023 Elena Mishina <lepata@altlinux.org> 10.2-alt5
- update screenshots
- small improvements

* Fri Jun 30 2023 Elena Mishina <lepata@altlinux.org> 10.2-alt4
- typo fixes, small improvements

* Fri Jun 16 2023 Elena Mishina <lepata@altlinux.org> 10.2-alt3
- update to ALT Kworkstation 10.2RC1

* Thu Jun 01 2023 Elena Mishina <lepata@altlinux.org> 10.2-alt2
- update to ALT Kworkstation 10.2beta3
- system-management: add userpasswd, alt-customize-branding
- desktop-software: skanpage, haruna

* Wed Mar 29 2023 Elena Mishina <lepata@altlinux.org> 10.2-alt1
- update to ALT Kworkstation 10.2beta

* Thu Oct 13 2022 Elena Mishina <lepata@altlinux.org> 10.1-alt5
- update to ALT Kworkstation 10.1

* Tue Sep 13 2022 Elena Mishina <lepata@altlinux.org> 10.1-alt4
- update to ALT Kworkstation 10.1rc1

* Wed Aug 03 2022 Elena Mishina <lepata@altlinux.org> 10.1-alt3
- update to ALT Kworkstation 10.1beta2

* Wed Jul 13 2022 Elena Mishina <lepata@altlinux.org> 10.1-alt2
- fix typos (closes: #43144, #43151, #43143)

* Fri Jun 24 2022 Elena Mishina <lepata@altlinux.org> 10.1-alt1
- update to ALT Kworkstation 10.1beta

* Wed Apr 06 2022 Elena Mishina <lepata@altlinux.org> 10.0-alt4
- update screenshots
- small improvements

* Thu Mar 17 2022 Elena Mishina <lepata@altlinux.org> 10.0-alt3
- update to ALT Kworkstation 10.0RC2

* Fri Feb 18 2022 Elena Mishina <lepata@altlinux.org> 10.0-alt2
- update to ALT Kworkstation 10.0RC1

* Tue Jan 18 2022 Elena Mishina <lepata@altlinux.org> 10.0-alt1
- update to ALT Kworkstation 10.0beta

* Fri Aug 20 2021 Elena Mishina <lepata@altlinux.org> 9.2-alt2
- server-network delete alterator-net-domain, squid, squidmill, dhcp, ulogd
- update screenshots
- typo fixes, small improvements

* Wed Jul 07 2021 Elena Mishina <lepata@altlinux.org> 9.2-alt1
- update to ALT Kworkstation 9.2

* Tue Jul 06 2021 Artem Zolochevskiy <azol@altlinux.org> 9.1-alt5
- reduce package size

* Tue Apr 06 2021 Elena Mishina <lepata@altlinux.org> 9.1-alt4
- fix some typos
- update screenshots
- update info: network-configuration

* Tue Mar 02 2021 Elena Mishina <lepata@altlinux.org> 9.1-alt3
- update to ALT Kworkstation 9.1RC3
- system-management: add CUPS web-interface, group policy
- desktop-software: add search files (dolhin)
- functional: add alt-csp-cryptopro, luks password
- install-packages-advanced: add epm

* Tue Dec 15 2020 Elena Mishina <lepata@altlinux.org> 9.1-alt2
- update to ALT Kworkstation 9.1RC1
- add OEM-mode

* Wed Sep 09 2020 Elena Mishina <lepata@altlinux.org> 9.1-alt1
- update to ALT Kworkstation 9.1Beta
- add fleet-commander

* Tue Jul 21 2020 Elena Mishina <lepata@altlinux.org> 9.0-alt3
- update restrictions section
- update screenshots
- fix some typos

* Mon Jun 29 2020 Elena Mishina <lepata@altlinux.org> 9.0-alt2
- system-management add FreeIPA, sambadc server, autostart/save sessions
- starting-os add qtvirtualkeyboard
- server-network add alterator
- restrictions add altha, kiosk
- functionl add openvpn-gost, openssh-gost

* Thu Apr 09 2020 Elena Mishina <lepata@altlinux.org> 9.0-alt1
- update to ALT Kworkstation 9.0

* Mon Mar 02 2020 Elena Mishina <lepata@altlinux.org> 8.90-alt6
- desktop-software add ark
- desktop-software add dolhin hash, encrypt GOST
- system-management add kde5-kcm-grub2
- system-management add sessions (sddm, krdc, alt-app-starter)

* Wed Feb 05 2020 Elena Mishina <lepata@altlinux.org> 8.90-alt5
- update to 8.95
- update desktop-software section

* Thu Jan 16 2020 Elena Mishina <lepata@altlinux.org> 8.90-alt4
- desktop-software add discover
- desktop-software add ksysguard
- update screenshots

* Mon Dec 23 2019 Elena Mishina <lepata@altlinux.org> 8.90-alt3
- updated to latest public distr

* Tue Aug 13 2019 Elena Mishina <lepata@altlinux.org> 8.90-alt2
Beta version of ALT Kworkstation 9.0

* Mon Aug 05 2019 Elena Mishina <lepata@altlinux.org> 8.90-alt1
Alpha version of ALT Kworkstation 9.0

* Mon Nov 19 2018 Elena Mishina <lepata@altlinux.org> 8.3-alt1
- Version fix

* Wed Oct 17 2018 Elena Mishina <lepata@altlinux.org> 8.2-alt3
- fix typo
- update documentation

* Fri Mar 16 2018 Elena Mishina <lepata@altlinux.org> 8.2-alt2
- update documentation

* Tue Aug 29 2017 Elena Mishina <lepata@altlinux.org> 8.2-alt1
- Version fix

* Wed May 31 2017 Elena Mishina <lepata@altlinux.org> 8.1-alt5
- renamed docs-kworkstation->docs-alt-kworkstation

* Wed May 24 2017 Elena Mishina <lepata@altlinux.org> 8.1-alt4
- fix typo
- update doc

* Fri Feb 10 2017 Elena Mishina <lepata@altlinux.org> 8.1-alt3
- update Conflicts list

* Thu Jan 19 2017 Artem Zolochevskiy <azol@altlinux.ru> 8.1-alt2
- updated to latest public distr

* Fri Jan 13 2017 Artem Zolochevskiy <azol@altlinux.ru> 8.1-alt1
- renamed to alt-kworkstation

* Sat Sep 24 2016 Artem Zolochevskiy <azol@altlinux.org> 8.0-alt1
- initial kworkstation doc

* Sat Mar 5 2016 Artem Zolochevskiy <azol@altlinux.org> 7.0.5-alt3
- fix changelog

* Sat Mar 5 2016 Artem Zolochevskiy <azol@altlinux.org> 7.0.5-alt2
- rebuild with publclian4

* Sat Jan 23 2016 Artem Zolochevskiy <azol@altlinux.org> 7.0.5-alt1
- update to 7.0.5

* Tue Aug 19 2014 Artem Zolochevskiy <azol@altlinux.ru> 7.0.3-alt1
- update doc
- switch to publican

* Sat Jul 13 2013 Alexandr Boltris <alex@altlinux.org> 7.0.0-alt2
- Version fix

* Wed Jul 10 2013 Alexandr Boltris <alex@altlinux.org> 7.0.0-alt1
- Add info about support *.docx in app libreOffice
  (thx Nickolay Rogalskiy)
- add 11 step to "install-guide" This step is about setting up
  password for LUKS partition(s) (thx Nickolay Rogalskiy)
- desktop-software/internet/im: telepathy replaces kopete
- desktop-software/multimedia/kde: remove Dragonplayer
- install-guide: added section for RAID, LVM and LUSK setup
- install-guide: update installation from USB flash
- support/index.txt: add more Community/Company links
  (thx Artem Zolochevskiy)
- whatis-alt: added text about platform (p7)
- update screenshots
- spellcheck

* Tue Jun 25 2013 Artem Zolochevskiy <azol@altlinux.ru> 6.0.2-alt1
- update dvd- usb-burn section

* Mon Mar 19 2012 Artem Zolochevskiy <azol@altlinux.ru> 6.0.1-alt1
- update for 6.0.1

* Fri Mar 09 2012 Artem Zolochevskiy <azol@altlinux.ru> 6.0-alt14
- fix some typos

* Tue Mar 08 2012 Artem Zolochevskiy <azol@altlinux.ru> 6.0-alt13
- improve sumode section
- add docs-lxdesktop, docs-lxdesktop-lite to conflicts list

* Fri Oct 21 2011 Artem Zolochevskiy <azol@altlinux.ru> 6.0-alt9
- update documentation
- closes bug: #26457

* Mon Aug 29 2011 Artem Zolochevskiy <azol@altlinux.ru> 6.0-alt8
- fix some typos

* Fri Aug 26 2011 Artem Zolochevskiy <azol@altlinux.ru> 6.0-alt7
- update

* Fri Aug 19 2011 Alexandr Boltris <alex@altlinux.org> 6.0-alt6
- fix previous changelog entry

* Fri Aug 18 2011 Alexandr Boltris <alex@altlinux.org> 6.0-alt5
- update

* Thu Aug 18 2011 Alexandr Boltris <alex@altlinux.org> 6.0-alt4
- update

* Fri Jul 01 2011 Alexandr Boltris <alex@altlinux.org> 6.0-alt3
- some rephrasings / typo fixes

* Fri Jun 09 2011 Alexandr Boltris <alex@altlinux.ru> 6.0-alt2
- system-management: add initial network section
- kde-quickstart: update system-tray description
- add packages section
- desktop-software: update software descriptions
- some rephrasings / typo fixes
- update screenshots

* Mon Jun 06 2011 Artem Zolochevskiy <azol@altlinux.ru> 6.0-alt1
- update for ALT Linux 6.0 KDesktop

* Mon Mar 07 2011 Artem Zolochevskiy <azol@altlinux.ru> 5.0-alt8
- update Conflicts list

* Fri Feb 26 2010 Artem Zolochevskiy <azol@altlinux.ru> 5.0-alt7
- install-guide: fix info on RAID creation during install
- whatis-alt: fix 'Le Mythe de Sisyphe' link
- add docs-school-terminal to Conflicts list

* Mon Feb 22 2010 Artem Zolochevskiy <azol@altlinux.ru> 5.0-alt6
- simplify datetime section (#19084)
- typo and punctuation fixes
- small rephrasings

* Fri Jan 29 2010 Artem Zolochevskiy <azol@altlinux.ru> 5.0-alt5
- typo fixes, small improvements

* Wed Dec 23 2009 Artem Zolochevskiy <azol@altlinux.ru> 5.0-alt4
- update screenshots (thx Sergey V Turchin)

* Fri Dec 18 2009 Artem Zolochevskiy <azol@altlinux.ru> 5.0-alt3
- add initial 'applications' section

* Fri Nov 27 2009 Artem Zolochevskiy <azol@altlinux.ru> 5.0-alt2
- add dolphin section

* Thu Nov 26 2009 Artem Zolochevskiy <azol@altlinux.ru> 5.0-alt1
- initial build for Sisyphus
  + based on docs-desktop-5.0-alt8 package
