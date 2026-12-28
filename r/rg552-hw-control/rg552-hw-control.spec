Name: rg552-hw-control
Version: 0.3
Release: alt1

Summary: Set of tools for hardware control on Anbernic RG552

License: GPLv2
Group: System/Configuration/Boot and Init
ExclusiveArch: aarch64
BuildRequires(pre): rpm-macros-systemd

Packager: Artyom Bystrov <arbars@altlinux.org>

Source: %name-%version.tar

%description
%summary

%prep
%setup -n %name-%version

%install
install -Dm0755 rg552-wifi %buildroot%_bindir/rg552-wifi

install -Dm0644 rg552-wifi.service %buildroot%_unitdir/rg552-wifi.service

mkdir -p %buildroot%_presetdir
install -m 0644 20-rg552-hardware.preset %buildroot%_presetdir/


%post
%post_service rg552-fancontrol.service
%post_service rg552-wifi.service

%preun
%preun_service rg552-fancontrol
%preun_service rg552-wifi

%files
%_bindir/rg552-wifi
%_unitdir/rg552-wifi.service
# %%_udevrulesdir/*.rules
%_presetdir/20-rg552-hardware.preset

%changelog
* Fri Nov 20 2026 Artyom Bystrov <arbars@altlinux.org> 0.3-alt1
- Remove fan control

* Sat Dec 07 2024 Oleg Shchavelev <oleg@altlinux.org> 0.2-alt1
- NMU: add support of fan speed control by GUI plugin in phosh-mobile-settings,
  see https://github.com/Maks1mS/rg552-hw-control (thx to Maks1mS)

* Mon Jul 01 2024 Anton Midyukov <antohami@altlinux.org> 0.1-alt5
- NMU: rg552-fancontrol, rg552-wifi: do nothing if the device model is not
  Anbernic RG552
- NMU: spec: cleanup commented out lines for udev rules

* Sat Jun 22 2024 Artyom Bystrov <arbars@altlinux.org> 0.1-alt4
- Minor spec clean

* Sat Jun 15 2024 Artyom Bystrov <arbars@altlinux.org> 0.1-alt3
- Add preset file

* Tue Jun  4 2024 Artyom Bystrov <arbars@altlinux.org> 0.1-alt2
- Add post section

* Tue May 28 2024 Artyom Bystrov <arbars@altlinux.org> 0.1-alt1
- Initial commit for Sisyphus
