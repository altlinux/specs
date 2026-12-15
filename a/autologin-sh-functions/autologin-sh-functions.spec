Name: autologin-sh-functions
Version: 0.3.5
Release: alt1

Summary: helper functions for autologin setup
License: GPL-2.0-or-later
Group: System/Base

URL: https://altlinux.org/autologin
Source: %name-%version.tar

BuildArch: noarch

%description
%summary.

%prep
%setup

%install
install -pDm644 %name %buildroot%_bindir/%name

%files
%doc README
%_bindir/*

# TODO: multiseat support (see autologin-sh-functions/TODO)?

%changelog
* Tue Dec 15 2026 Kirill Unitsaev <fiersik@altlinux.org> 0.3.5-alt1
- Add greetd support (ALT #61913).

* Tue Aug 25 2026 Anton Midyukov <antohami@altlinux.org> 0.3.4-alt1
- Add /etc/sysconfig/disable_autologin.flag support.

* Fri Aug 21 2026 Anton Midyukov <antohami@altlinux.org> 0.3.3-alt1
- Add plasmalogin support.

* Fri Dec 05 2025 Anton Midyukov <antohami@altlinux.org> 0.3.2-alt1
- Do not check for availability /usr/bin/X.

* Thu May 29 2025 Sergey V Turchin <zerg@altlinux.org> 0.3.1-alt1
- enable wayland sessions for new NVIDIA cards on lightdm

* Thu Apr 24 2025 Sergey V Turchin <zerg@altlinux.org> 0.3.0-alt1
- setup wayland session by default for lightdm

* Fri Sep 22 2023 Anton Midyukov <antohami@altlinux.org> 0.2.11-alt2
- Fix detect and disable /etc/gdm/custom.conf (gdm >= 45)

* Fri Sep 22 2023 Anton Midyukov <antohami@altlinux.org> 0.2.11-alt1
- fix autologin for gdm >= 45

* Fri Oct 14 2022 Anton Midyukov <antohami@altlinux.org> 0.2.10-alt1
- fixed return code of al_backup function when config does not exist
- overwrite AUTOLOGIN_CFG
- replace 'egrep' with 'grep -E'

* Fri Sep 11 2020 Michael Shigorin <mike@altlinux.org> 0.2.9-alt1
- do not break install-time multiseat group autologin setup

* Sun Aug 23 2020 Michael Shigorin <mike@altlinux.org> 0.2.8-alt1
- restrict lightdm autologin to seat0

* Tue Jun 04 2019 Anton Midyukov <antohami@altlinux.org> 0.2.7-alt1
- Fix detect default sessions for lightdm

* Mon Jun 03 2019 Andrey Cherepanov <cas@altlinux.org> 0.2.6-alt2
- Enable autoreq, drop lightdm from autorequirements (ALT #36805).

* Sun Jun 02 2019 Anton Midyukov <antohami@altlinux.org> 0.2.6-alt1.1
- AutoReq: noshell

* Fri May 31 2019 Andrey Cherepanov <cas@altlinux.org> 0.2.6-alt1
- Rewrite check of autologin-session in lightdm (ALT #36805).

* Mon May 27 2019 Andrey Cherepanov <cas@altlinux.org> 0.2.5-alt1
- Detect default session for lightdm (ALT #36794).

* Fri Mar 10 2017 Anton Midyukov <antohami@altlinux.org> 0.2.4-alt1
- Added autologin for lxdm (Closes: 33216)

* Mon Oct 24 2016 Michael Shigorin <mike@altlinux.org> 0.2.3-alt1
- sddm wants nopasswdlogin now (like lightdm/gdm)

* Tue May 03 2016 Michael Shigorin <mike@altlinux.org> 0.2.2-alt1
- fixed lxqt/sddm case

* Mon Jan 25 2016 Andrey Cherepanov <cas@altlinux.org> 0.2.1-alt1
- extend API with al_possible()

* Thu Dec 03 2015 Michael Shigorin <mike@altlinux.org> 0.2-alt1
- update for installed system case as well (see #30037)

* Wed Oct 07 2015 Michael Shigorin <mike@altlinux.org> 0.1-alt1
- initial release (based on mkimage-profiles 1.1.75)
