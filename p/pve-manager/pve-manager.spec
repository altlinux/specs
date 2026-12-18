%def_enable check

%global _unpackaged_files_terminate_build 1
%add_findreq_skiplist %perl_vendor_privlib/PVE/ExtMetric.pm
%add_findreq_skiplist %perl_vendor_privlib/PVE/Status/InfluxDB.pm
%add_findreq_skiplist %perl_vendor_privlib/PVE/Jobs.pm

%define ver_major 9.3
%define ver_minor 1
Name: pve-manager
Summary: The Proxmox Virtual Environment
Version: %ver_major.%ver_minor
Release: alt1
License: AGPL-3.0+ and GPLv3 and MIT and OFL-1.1
Group: System/Servers
Url: https://git.proxmox.com/
Vcs: git://git.proxmox.com/git/pve-manager.git

ExclusiveArch: x86_64 aarch64

BuildRequires(pre): rpm-macros-systemd
BuildRequires(pre): rpm-macros-javascript

Requires: apt-log >= 0.1-alt3
Requires: cstream lzop zstd wget schedutils gdisk hdparm rsync pciutils
Requires: perl-LWP-Protocol-https
Requires: libpve-manager-perl = %version-%release
Requires: pve-vncterm >= 1.9.2 pve-novnc >= 1.6.0.4 pve-spiceterm pve-xtermjs >= 4.7.1 pve-yew-mobile-gui >= 0.5.1 pve-acme
Requires: proxmox-firewall >= 1.2.6 pve-i18n >= 3.2.0
Requires: pve-docs >= 9.2.21
Requires: pve-notify-worker
Requires: pve-apiclient >= 3.4.2 proxmox-termproxy >= 2.1.0
Requires: proxmox-widget-toolkit >= 5.2.24 proxmox-mini-journalreader >= 1.7.0
Requires: fonts-font-awesome fonts-otf-fontawesome fonts-font-logos javascript-extjs >= 7.0.0 javascript-qrcodejs
Requires: perl-Net-SSLeay perl-Term-ReadLine-Gnu
Requires: sequoia-sqv

Source: %name-%version.tar
Source2: 50-pve.preset
Source6: basealt_logo.png
Source8: basealt_favicon.ico
Source9: basealt_logo-128.png

Source10: sencha-touch.tgz

BuildRequires: pve-doc-generator >= 9.3.1-alt1 xmlto perl-Pod-Parser
BuildRequires: pve-storage >= 9.1.24 pve-cluster >= 9.1.13
BuildRequires: pve-common >= 9.2.15 pve-guest-common >= 6.0.13
BuildRequires: libpve-cluster-perl >= 9.1.11 libpve-cluster-api-perl >= 9.1.8
BuildRequires: pve-container >= 6.1.25 pve-qemu-server >= 9.2.21
BuildRequires: pve-network >= 1.6.11 libpve-notify-perl
BuildRequires: libproxmox-rs-perl >= 0.4.4-alt2 libpve-rs-perl >= 0.16.9
BuildRequires: pve-acme pve-http-server >= 6.0.6 pve-access-control >= 9.2.3
BuildRequires: proxmox-widget-toolkit >= 5.2.24
BuildRequires: perl(AptPkg/Cache.pm) perl(File/ReadBackwards.pm) perl(Template.pm) perl(Net/DNS/Resolver.pm)
BuildRequires: unzip gnupg
BuildRequires: update-kernel

%if_enabled check
BuildRequires: perl(Test/More.pm) perl(Test/MockModule.pm)
BuildRequires: perl(Text/Balanced.pm)
%endif

%description
This package contains the PVE management tools

# The documentation generator needs the Perl API without the web UI and its help files.
%package -n libpve-manager-perl
Summary: Perl modules for the PVE management API and command line tools
Group: Development/Perl
Conflicts: pve-manager < 9.3.1-alt1
Requires: pve-common >= 9.2.15 pve-guest-common >= 6.0.13
Requires: pve-storage >= 9.1.24 pve-cluster >= 9.1.13
Requires: libpve-cluster-perl >= 9.1.11 libpve-cluster-api-perl >= 9.1.8
Requires: pve-access-control >= 9.2.3 pve-http-server >= 6.0.6
Requires: pve-network >= 1.6.11 libpve-notify-perl >= 9.1.12
Requires: pve-container >= 6.1.25 pve-firewall pve-ha-manager >= 5.2.7 pve-qemu-server >= 9.2.21
Requires: libproxmox-rs-perl >= 0.4.4-alt2 libpve-rs-perl >= 0.16.9
Requires: librados2-perl >= 1.3.1

%description -n libpve-manager-perl
Perl modules implementing the PVE management API, services and CLI.

%prep
%setup
# sencha-touch
tar xf %SOURCE10

grep '/var/run' * -rl | while read f; do
    sed -i 's|/var/run|/run|' $f
done
sed -i 's|}/lib/systemd/|}%_systemddir/|' defines.mk

%build
%make PACKAGE="pve-manager" VERSION="%ver_major-%ver_minor" PVERELEASE="%ver_major" REPOID="%release"

%install
%makeinstall_std

install -m0644 %SOURCE6 %buildroot%_datadir/%name/images/basealt_logo.png
install -m0644 %SOURCE8 %buildroot%_datadir/%name/images/favicon.ico
install -m0644 %SOURCE9 %buildroot%_datadir/%name/images/logo-128.png

# sencha-touch
mkdir -p %buildroot%_jsdir/
cp -p -r sencha-touch %buildroot%_jsdir/

# fix config backup job retention
mkdir -p %buildroot%_localstatedir/%name/jobs

mkdir -p %buildroot%_localstatedir/%name/apl-info

mkdir -p %buildroot%_tmpfilesdir
cat << __EOF__ > %buildroot%_tmpfilesdir/%name.conf
d /run/pveproxy 0700 www-data www-data -
f /var/lock/pveproxy.lck 0644 www-data www-data
f /var/lock/spiceproxy.lck 0644 www-data www-data
__EOF__

# Enable autostart pvenetcommit.service
mkdir -p %buildroot%_unitdir/sysinit.target.wants
ln -r -s %buildroot%_unitdir/pvenetcommit.service %buildroot%_unitdir/sysinit.target.wants

# Install systemd preset
mkdir -p %buildroot%_presetdir
install -m 0644 %SOURCE2 %buildroot%_presetdir/50-pve.preset

# Cleanup
rm -rf %buildroot%_sysconfdir/apt
rm -rf %buildroot%_sysconfdir/initramfs-tools
#rm -f  %buildroot%_sysconfdir/modprobe.d/pve-blacklist.conf
rm -rf %buildroot%_sysconfdir/network
#rm -f  %buildroot%_unitdir/pve-daily-update.service
#rm -f  %buildroot%_unitdir/pve-daily-update.timer
rm -f  %buildroot%_unitdir/pvebanner.service
#rm -f  %buildroot%_unitdir/pvenetcommit.service
rm -f  %buildroot%_bindir/pvebanner
rm -f  %buildroot%_bindir/pvesubscription
#rm -f  %buildroot%_bindir/pveupgrade
#rm -f  %buildroot%_datadir/doc/pve-manager/aplinfo.dat
rm -f  %buildroot%_man1dir/pvesubscription.1*
#rm -f  %buildroot%_man1dir/pveupgrade.1*
rm -f  %buildroot%_man1dir/pve6to7.1*
rm -f  %buildroot%_bindir/pve6to7
rm -f  %buildroot%_bindir/pve7to8
rm -f  %buildroot%_man1dir/pve7to8.1*

%post
%post_systemd_postponed pvedaemon.service pvestatd.service pveproxy.service spiceproxy.service pvescheduler.service pve-daily-update.timer

if test ! -e /var/lib/pve-manager/apl-info/download.proxmox.com; then
    mkdir -p /var/lib/pve-manager/apl-info
    cp /usr/share/doc/pve-manager/aplinfo.dat /var/lib/pve-manager/apl-info/download.proxmox.com
fi

%triggerun -- %name < 9.0.0
if [ $2 -gt 0 ]; then
    # PVE 8 to 9 upgrade
    if test -e /etc/lvm/lvm.conf && grep "^\s*thin_check_options" /etc/lvm/lvm.conf | grep -qv -- "--clear-needs-check-flag"; then
        printf '\nNOTE: Detected override for 'thin_check_options' without '--clear-needs-check-flag' option in /etc/lvm/lvm.conf\n'
        printf 'Add the option to the override or thin pools with minor issues might not automatically activate anymore!\n\n'
    fi
fi

%preun
%preun_systemd pvedaemon.service pvestatd.service pveproxy.service spiceproxy.service pvescheduler.service pve-daily-update.timer

%check
%if_enabled check
%make -C test test-pveproxy-utf8 test-tasks-utf8 test-apt-repository-schema test-report-alt
%endif

%files
%doc debian/copyright
%_datadir/doc/%name
%_datadir/bash-completion/completions/*
%_datadir/zsh/vendor-completions/*
%_sysconfdir/logrotate.d/pve
%config(noreplace) %_sysconfdir/vzdump.conf
%_unitdir/*.service
%_unitdir/*.timer
%_unitdir/*.target
%_unitdir/ceph-*.service.d/*
%_unitdir/cephfs-mirror@.service.d
%_unitdir/rbdmap.service.d
%_unitdir/vitastor-*.service.d/*
/usr/libexec/proxmox/pve-vitastor-render-config
%_unitdir/sysinit.target.wants/*
%_presetdir/50-pve.preset
%_systemd_dir/network/99-default.link.d/proxmox-mac-address-policy.conf
%config %_sysconfdir/modprobe.d/pve-blacklist.conf
%_tmpfilesdir/%name.conf
%_bindir/*
%_datadir/%name
%_localstatedir/%name
%_localstatedir/vz
%attr(0770,root,www-data) %_logdir/pveproxy
%_man1dir/*
%_man8dir/*
%_jsdir/sencha-touch

%files -n libpve-manager-perl
%perl_vendor_privlib/PVE/*.pm
%perl_vendor_privlib/PVE/API2/*.pm
%perl_vendor_privlib/PVE/API2/Hardware
%perl_vendor_privlib/PVE/API2/Ceph
%perl_vendor_privlib/PVE/API2/Vitastor
%perl_vendor_privlib/PVE/API2/Cluster
%perl_vendor_privlib/PVE/CLI/*.pm
%perl_vendor_privlib/PVE/Ceph
%perl_vendor_privlib/PVE/Vitastor
%perl_vendor_privlib/PVE/Jobs
%perl_vendor_privlib/PVE/Service
%perl_vendor_privlib/PVE/Status

%changelog
* Wed Dec 16 2026 Sergey Konev <darisishe@altlinux.org> 9.3.1-alt1
- 9.3.1.
- Use apt-log for the node package history and report APT-RPM hold rules.
- Require the notification queue worker and the updated PVE stack.
- Split the Perl modules into libpve-manager-perl for API documentation builds.
- Use the configured ALT repositories in the Ceph installation wizard.

* Fri Nov 27 2026 Sergey Konev <darisishe@altlinux.org> 9.2.26-alt3
- Accepted RPM repositories in the APT API response schema.
- Accepted RPM package names in the changelog API.
- Checked the RPM database when validating the package update cache.
- Removed subscription diagnostics and used ALT tools to report installed kernels.

* Thu Nov 26 2026 Sergey Konev <darisishe@altlinux.org> 9.2.26-alt2
- Reverted kernel CephFS cipher policy and RBD NBD migration workarounds.
- Recognized the Ceph AES256K backport in ALT kernel-image-6.18 >= 6.18.65-alt1.

* Tue Nov 10 2026 Alexey Shabalin <shaba@altlinux.org> 9.2.26-alt1
- 9.2.26.
- Kept kernel CephFS keys behind cipher compatibility checks.
- Checked Ceph client packages through the APT API on ALT nodes.
- Allowed RBD key migration via rbd-nbd on older kernels.
- Checked cipher availability before adding kernel CephFS storage.

* Tue Nov 03 2026 Alexey Shabalin <shaba@altlinux.org> 9.2.25-alt1
- 9.2.25
- Add vitastor management support
- Updated build and runtime dependencies, including the online help generator.
- Packaged CephFS mirror and RBD map service ordering drop-ins.
- Fixed CSRF tokens for Unicode users after reloading the web interface.
- Encoded rendered HTML as UTF-8, including consent text.
- Fixed task archive ownership checks for Unicode users and API tokens.
- Required compatible authentication and task list handling libraries.


* Wed Sep 30 2026 Sergey Konev <darisishe@altlinux.org> 9.2.5-alt6
- Avoid running pveam update before pve-ha-manager is installed (Closes: 60268)

* Sun Aug 30 2026 Sergey Konev <darisishe@altlinux.org> 9.2.5-alt5
- Preserve locale for web shell sessions (Closes: 60261)

* Wed Aug 19 2026 Sergey Konev <darisishe@altlinux.org> 9.2.5-alt4
- ui: fix datacenter option dialog layout for long translations (Closes: 57244)
- ui: guest import: handle deleted form values locally (Closes: 60157)
- Require the nftables-based proxmox-firewall backend

* Sun Aug 02 2026 Sergey Konev <darisishe@altlinux.org> 9.2.5-alt3
- Adapt 'pveceph install' (Closes: 60054)

* Tue Jul 21 2026 Sergey Konev <darisishe@altlinux.org> 9.2.5-alt2
- ceph: tolerate FQDN hostnames in OSD metadata checks (Closes: 59881)

* Tue Jul 21 2026 Sergey Konev <darisishe@altlinux.org> 9.2.5-alt1
- 9.2.5
- UI/UX: allow setting 'nesting' for privileged container (Closes: 57922)
- UI/UX: fix datacenter option dialog field layout (Closes: 57243, 57244)
- Write node DNS settings through ifupdown2 (Closes: 55545)

* Mon Jul 06 2026 Sergey Konev <darisishe@altlinux.org> 9.2.3-alt2
- ceph: merge daemon metadata for FQDN hostnames

* Tue Jun 09 2026 Sergey Konev <darisishe@altlinux.org> 9.2.3-alt1
- 9.2.3

* Thu Jan 22 2026 Sergey Konev <darisishe@altlinux.org> 9.1.4-alt1
- 9.1.4

* Tue Sep 30 2025 Sergey Konev <darisishe@altlinux.org> 9.0.6-alt3
- Add Requires: pve-yew-mobile-gui (closes: #56097)

* Sun Sep 21 2025 Sergey Konev <darisishe@altlinux.org> 9.0.6-alt2
- apl: use sqv instead of gpgv to verify signatures

* Fri Aug 22 2025 Sergey Konev <darisishe@altlinux.org> 9.0.6-alt1
- 9.0.6

* Wed May 21 2025 Alexey Shabalin <shaba@altlinux.org> 8.4.1-alt2
- enable autostart pvenetcommit.service
- package pve-daily-update.timer and pve-daily-update.service
- install aplinfo.dat
- package config with blacklist nvidiafb module
- package 50-pve.preset for autoenable systemd services

* Thu Apr 17 2025 Konstantin Kozoriz <kozorizki@altlinux.org> 8.4.1-alt1
- 8.4.1

* Tue Mar 18 2025 Sergey Konev <darisishe@altlinux.org> 8.3.3-alt4
- fix UTF8 username in user.cfg (thx kustovdv@)

* Mon Feb 10 2025 Sergey Konev <darisishe@altlinux.org> 8.3.3-alt3
- Proper Requires for font-awesome
- Added font-logos requires

* Wed Feb 05 2025 Alexey Shabalin <shaba@altlinux.org> 8.3.3-alt2
- Revert "ALT: fix UTF-8 presentation".

* Fri Jan 24 2025 Sergey Konev <darisishe@altlinux.org> 8.3.3-alt1
- 8.3.3
- Fix UTF-8 presentation (thx @kustovdv)

* Mon Dec 16 2024 Sergey Konev <darisishe@altlinux.org> 8.3.1-alt1
- 8.3.1

* Fri Nov 22 2024 Alexey Shabalin <shaba@altlinux.org> 8.2.8-alt2
- disable check enabled ifupdown2 service
- install pvenetcommit.service

* Thu Nov 14 2024 Alexey Shabalin <shaba@altlinux.org> 8.2.8-alt1
- 8.2.8
- adapt web-interface for ALT apt-repm repo
- add update-kernel to pveupgrade

* Thu Oct 17 2024 Alexey Shabalin <shaba@altlinux.org> 8.2.7-alt1
- 8.2.7

* Thu Aug 29 2024 Andrew A. Vasilyev <andy@altlinux.org> 8.2.4-alt1
- 8.2.4

* Wed Jul 10 2024 Andrew A. Vasilyev <andy@altlinux.org> 8.1.10-alt2
- fix systemd path

* Fri Mar 29 2024 Andrew A. Vasilyev <andy@altlinux.org> 8.1.10-alt1
- 8.1.10

* Thu Feb 29 2024 Andrew A. Vasilyev <andy@altlinux.org> 8.1.4-alt1
- 8.1.4
- improve ifupdown2 support
- fix regexp for kernel build date

* Mon Feb 05 2024 Andrew A. Vasilyev <andy@altlinux.org> 7.4.17-alt1
- 7.4-17
- revert changing gpg to sq
- add sencha-touch to system location

* Tue Dec 26 2023 Andrew A. Vasilyev <andy@altlinux.org> 7.4.3-alt7
- add support for ifupdown2

* Thu Jun 01 2023 Andrew A. Vasilyev <andy@altlinux.org> 7.4.3-alt6
- add more Requires, update required versions

* Thu May 25 2023 Andrew A. Vasilyev <andy@altlinux.org> 7.4.3-alt5
- add copyright file

* Fri May 05 2023 Andrew A. Vasilyev <andy@altlinux.org> 7.4.3-alt4
- revert old commit, fix vzdump parsing in jobs.cfg

* Thu May 04 2023 Andrew A. Vasilyev <andy@altlinux.org> 7.4.3-alt3
- add Restart=on-failure to several services

* Wed May 03 2023 Andrew A. Vasilyev <andy@altlinux.org> 7.4.3-alt2
- use %%preun_systemd/%%post_systemd_postponed

* Fri Mar 24 2023 Andrew A. Vasilyev <andy@altlinux.org> 7.4.3-alt1
- 7.4-3

* Fri Mar 10 2023 Andrew A. Vasilyev <andy@altlinux.org> 7.3.6-alt1
- 7.3-6

* Mon Feb 20 2023 Alexey Shabalin <shaba@altlinux.org> 7.2.15-alt4
- change delimiter between major and minor parts of the VERSION

* Mon Feb 20 2023 Alexey Shabalin <shaba@altlinux.org> 7.2.11-alt5
- change delimiter between major and minor parts of the VERSION

* Sat Feb 04 2023 Alexey Shabalin <shaba@altlinux.org> 7.2.15-alt3
- package /var/lib/pve-manage/jobs for fix config backup jobs

* Thu Jan 12 2023 Alexey Shabalin <shaba@altlinux.org> 7.2.15-alt2
- fix show version

* Wed Nov 23 2022 Andrew A. Vasilyev <andy@altlinux.org> 7.2.15-alt1
- 7.2-15

* Wed Nov 16 2022 Andrew A. Vasilyev <andy@altlinux.org> 7.2.12-alt2
- fix "Outdated OSDs"
- do not add proxmox-offline-mirror-helper package

* Mon Nov 14 2022 Alexey Shabalin <shaba@altlinux.org> 7.2.12-alt1
- 7.2-12

* Tue Nov 08 2022 Andrew A. Vasilyev <andy@altlinux.org> 7.2.11-alt2
- fix for Help button in Notes Editor

* Mon Oct 03 2022 Alexey Shabalin <shaba@altlinux.org> 7.2.11-alt1
- 7.2-11

* Wed Jul 06 2022 Andrew A. Vasilyev <andy@altlinux.org> 7.2.6-alt1
- 7.2-6

* Thu May 05 2022 Andrew A. Vasilyev <andy@altlinux.org> 7.2.3-alt1
- 7.2-3

* Wed Mar 16 2022 Alexey Shabalin <shaba@altlinux.org> 7.1.10-alt1
- 7.1-10
- build pve-manager only, all other build as separated packages.

* Mon Jan 24 2022 Alexey Shabalin <shaba@altlinux.org> 7.0.11-alt5
- build with external packages:
  + proxmox-mini-journalreader
  + proxmox-widget-toolkit
  + pve-i18n
  + javascript-extjs
  + javascript-bootstrap
  + javascript-jquery

* Sun Nov 07 2021 Valery Inozemtsev <shrek@altlinux.ru> 7.0.11-alt4
- pve-mini-journalreader, pve-widget-toolkit moved to subpackages

* Fri Oct 22 2021 Valery Inozemtsev <shrek@altlinux.ru> 7.0.11-alt3
- package trustedkeys.gpg to make pveam functioning

* Mon Oct 04 2021 Andrew A. Vasilyev <andy@altlinux.org> 7.0.11-alt2
- restart network to apply new settings, no need for ifupdown2

* Thu Sep 23 2021 Valery Inozemtsev <shrek@altlinux.ru> 7.0.11-alt1
- pve-manager 7.0-11
- pve-container 4.0-9
- pve-firewall 4.2-2
- pve-ha-manager 3.3-1
- qemu-server 7.0-13
- pve-guest-common 4.0-2
- pve-http-server 4.0-2
- pve-widget-toolkit 3.3-6
- pve-i18n 2.5-1

* Thu Jul 08 2021 Valery Inozemtsev <shrek@altlinux.ru> 6.3.3-alt5
- pve-container@.service wants pve-lxc-syscalld.service

* Mon Jun 28 2021 Valery Inozemtsev <shrek@altlinux.ru> 6.3.3-alt4
- pve-guests.service wants qmeventd.service

* Mon May 31 2021 Valery Inozemtsev <shrek@altlinux.ru> 6.3.3-alt3
- qemu-server: naming network interfaces as in branch p9

* Tue May 18 2021 Andrew A. Vasilyev <andy@altlinux.org> 6.3.3-alt2
- merge changelog with p9

* Fri Dec 11 2020 Valery Inozemtsev <shrek@altlinux.ru> 6.3.3-alt1
- pve-manager 6.3-3
- pve-container 3.3-2
- pve-firewall 4.1-3
- pve-ha-manager 3.1-1
- qemu-server 6.3-2
- pve-guest-common 3.1-3
- pve-http-server 3.1-1
- pve-widget-toolkit 2.4-3
- pve-i18n 2.2-2
- pve-acme 1.0.6

* Fri Oct 09 2020 Valery Inozemtsev <shrek@altlinux.ru> 6.2.4-alt2
- fixed booting VM on Kunpeng-920

* Fri Oct 09 2020 Valery Inozemtsev <shrek@altlinux.ru> 6.2.4-alt1.M90P.1
- fixed booting VM on Kunpeng-920

* Mon Aug 24 2020 Valery Inozemtsev <shrek@altlinux.ru> 6.2.4-alt1
- pve-manager 6.2-4
- pve-container 3.1-5
- pve-firewall 4.1-2
- qemu-server 6.2-2
- pve-ha-manager 3.0-9
- pve-guest-common 3.0-10
- pve-http-server 3.0-5
- pve-widget-toolkit 2.2-1
- pve-i18n 2.1-3
- pve-acme 1.0.4

* Fri Jul 17 2020 Valery Inozemtsev <shrek@altlinux.ru> 6.0.7-alt10
- fixed pvecfg.pm (closes: #38725)

* Wed Jan 22 2020 Valery Inozemtsev <shrek@altlinux.ru> 6.0.7-alt9
- qemu-server: fixed qxl display

* Tue Jan 21 2020 Valery Inozemtsev <shrek@altlinux.ru> 6.0.7-alt8
- pve-widget-toolkit: merged some upstream patches

* Wed Jan 15 2020 Valery Inozemtsev <shrek@altlinux.ru> 6.0.7-alt7
- fixed get/set timezone

* Thu Nov 28 2019 Valery Inozemtsev <shrek@altlinux.ru> 6.0.7-alt6
- qemu-server 6.0-9

* Wed Nov 20 2019 Valery Inozemtsev <shrek@altlinux.ru> 6.0.7-alt5
- pve-firewall 4.0-8
- fixed mini-journalreader on aarch64

* Wed Nov 13 2019 Valery Inozemtsev <shrek@altlinux.ru> 6.0.7-alt4
- fixed creation/launch of VM on aarch64 (closes: #37441)

* Thu Oct 17 2019 Valery Inozemtsev <shrek@altlinux.ru> 6.0.7-alt3
- fixed start pve-firewall

* Wed Sep 18 2019 Valery Inozemtsev <shrek@altlinux.ru> 6.0.7-alt2
- pve-manager 6.0-7
- pve-container 3.0-7

* Mon Aug 26 2019 Valery Inozemtsev <shrek@altlinux.ru> 6.0.6-alt1
- pve-manager 6.0-6
- pve-widget-toolkit 2.0-7

* Tue Aug 06 2019 Valery Inozemtsev <shrek@altlinux.ru> 6.0.5-alt1
- pve-manager 6.0-5
- pve-container 3.0-5
- pve-firewall 4.0-7
- qemu-server 6.0-7
- pve-ha-manager 3.0-2
- pve-guest-common 3.0-1
- pve-http-server 3.0-2
- pve-widget-toolkit 2.0-5
- pve-i18n 2.0-2

* Tue Jun 25 2019 Valery Inozemtsev <shrek@altlinux.ru> 5.4.6-alt3
- fixed aarch64 VM parameters

* Fri May 24 2019 Valery Inozemtsev <shrek@altlinux.ru> 5.4.6-alt2
- pve-mini-journalreader 1.1-1

* Mon May 20 2019 Valery Inozemtsev <shrek@altlinux.ru> 5.4.6-alt1
- pve-manager 5.4-6
- pve-container 2.0-39
- pve-firewall 3.0-21
- qemu-server 5.0-51
- pve-ha-manager 2.0-9
- pve-guest-common 2.0-20
- pve-http-server 2.0-13
- pve-widget-toolkit 1.0-28
- pve-i18n 1.1-4

* Fri Feb 01 2019 Valery Inozemtsev <shrek@altlinux.ru> 5.3.8-alt11
- pve-manager 5.3-8
- pve-container 2.0-33
- pve-firewall 3.0-17
- qemu-server 5.0-45
- pve-ha-manager 2.0-6
- pve-guest-common 2.0-19

* Wed Dec 12 2018 Valery Inozemtsev <shrek@altlinux.ru> 5.3.5-alt10
- pve-manager 5.3-5
- pve-container 2.0-31
- pve-firewall 3.0-16
- qemu-server 5.0-43
- pve-widget-toolkit 1.0-22
- extjs 6.0.1-2
- pve-i18n 1.0-9

* Mon Nov 26 2018 Valery Inozemtsev <shrek@altlinux.ru> 5.3.3-alt9
- pve-manager 5.3-3
- pve-container 2.0-30
- pve-firewall 3.0-15
- qemu-server 5.0-42
- pve-guest-common 2.0-18

* Wed Oct 10 2018 Valery Inozemtsev <shrek@altlinux.ru> 5.2.3-alt8
- pve-http-server 2.0-11

* Thu Oct 04 2018 Valery Inozemtsev <shrek@altlinux.ru> 5.2.3-alt7
- updated russian translation

* Tue Oct 02 2018 Valery Inozemtsev <shrek@altlinux.ru> 5.2.3-alt6
- pve-firewall 3.0-12

* Fri Sep 28 2018 Valery Inozemtsev <shrek@altlinux.ru> 5.2.3-alt5
- removed ubt

* Wed Sep 19 2018 Valery Inozemtsev <shrek@altlinux.ru> 5.2.3-alt4.S1
- fixed version check qemu 3.0.0

* Tue Sep 04 2018 Valery Inozemtsev <shrek@altlinux.ru> 5.2.3-alt3.S1
- pve-manager 5.2-3
- qemu-server 5.0-27

* Thu Aug 09 2018 Valery Inozemtsev <shrek@altlinux.ru> 5.2.2-alt2.S1
- updated russian translation

* Wed Jul 18 2018 Valery Inozemtsev <shrek@altlinux.ru> 5.2.2-alt1.S1
- pve-manager 5.2-2
- pve-container 2.0-24
- pve-firewall 3.0-10
- pve-ha-manager 2.0-5
- qemu-server 5.0-26
- pve-guest-common 2.0-17
- pve-http-server 2.0-9

* Wed Jan 10 2018 Valery Inozemtsev <shrek@altlinux.ru> 5.1.39-alt3.S1
- merged patches PCID flags from upstream

* Thu Dec 14 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.1.39-alt1.M80P.3
- backport to p8 branch

* Tue Dec 12 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.1.39-alt3
- pve-manager 5.1-39
- pve-firewall 3.0-5
- pve-ha-manager 2.0-4
- pve-http-server 2.0-8

* Tue Nov 28 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.1.35-alt1.M80P.1
- backport to p8 branch

* Mon Oct 23 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.1.35-alt2
- pve-manager 5.1-35

* Mon Oct 23 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.34-alt1
- pve-manager 5.0-34
- pve-container 2.0-17
- pve-firewall 3.0-3
- pve-ha-manager 2.0-3
- qemu-server 5.0-17
- pve-guest-common 2.0-13
- pve-http-server 2.0-6

* Mon Sep 25 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.24-alt5.M80C.8
- backport to c8 branch

* Thu Sep 21 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.24-alt5.M80P.8
- fixed creation osd in ceph 10

* Tue Sep 19 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.24-alt4.M80P.8
- backport to p8 branch

* Tue Sep 19 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.24-alt8
- pve-container 2.0-16

* Wed Aug 09 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.24-alt4.M80P.1
- backport to p8 branch

* Wed Aug 09 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.24-alt7
- don't uses ssh if install vzdump.cron to localhost (closes: #33746)
- qemu-server 5.0-15

* Fri Aug 04 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.24-alt3.M80P.1
- backport to p8 branch

* Fri Aug 04 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.24-alt6
- updates services list

* Thu Aug 03 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.24-alt2.M80P.1
- backport to p8 branch

* Thu Aug 03 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.24-alt5
- do not use force when migrating vm uses local device

* Tue Aug 01 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.24-alt1.M80P.1
- backport to p8 branch

* Tue Aug 01 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.24-alt4
- fixed FontAwesome path

* Tue Jul 25 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.24-alt3
- pve-container 2.0-15
- qemu-server 5.0-14

* Thu Jul 20 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.24-alt2
- pve-manager 5.0-24
- pve-firewall 3.0-2

* Thu Jul 20 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.23-alt0.M80P.1
- backport to p8 branch

* Mon Jul 17 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.23-alt1
- pve-manager 5.0-23
- pve-container 2.0-14
- qemu-server 5.0-13
- pve-ha-manager 2.0-2
- pve-guest-common 2.0-11
- pve-http-server 2.0-5

* Wed Jul 05 2017 Valery Inozemtsev <shrek@altlinux.ru> 4.4.1-alt15
- removed "Package version" button (closes: #33615)

* Tue Jun 20 2017 Valery Inozemtsev <shrek@altlinux.ru> 4.4.1-alt14
- firewall now works

* Wed Jun 14 2017 Valery Inozemtsev <shrek@altlinux.ru> 4.4.1-alt13
- fixed date/time column resize in snapshots (closes: #33528)

* Mon May 15 2017 Valery Inozemtsev <shrek@altlinux.ru> 4.4.1-alt12
- pve-container: added lxcnetdelbr script

* Thu May 11 2017 Valery Inozemtsev <shrek@altlinux.ru> 4.4.1-alt11
- various fixes

* Thu Apr 20 2017 Valery Inozemtsev <shrek@altlinux.ru> 4.4.1-alt10
- fixed create/start unprivileged container

* Tue Apr 18 2017 Valery Inozemtsev <shrek@altlinux.ru> 4.4.1-alt9
- fixed creation of containers by the user

* Mon Mar 27 2017 Valery Inozemtsev <shrek@altlinux.ru> 4.4.1-alt8
- added LSI Logic SAS 1068 support

* Sat Mar 25 2017 Valery Inozemtsev <shrek@altlinux.ru> 4.4.1-alt7
- corrected the names of MegaRAID SAS controllers

* Sat Mar 25 2017 Valery Inozemtsev <shrek@altlinux.ru> 4.4.1-alt6
- added LSI MegaRAID SAS 2108 support

* Mon Feb 20 2017 Valery Inozemtsev <shrek@altlinux.ru> 4.4.1-alt5
- fixed node network status

* Mon Dec 12 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.4.1-alt4
- 4.4-1
- pve-container 1.0-88

* Thu Dec 08 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.3.14-alt3
- install regular file to cron.d (closes: #32835)

* Wed Dec 07 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.3.14-alt2
- 4.3-14
- qemu-server 4.0-101

* Mon Dec 05 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.3.13-alt1
- 4.3-13
- pve-container 1.0-87
- pve-firewall 2.0-33
- pve-ha-manager 1.0-38
- qemu-server 4.0-100

* Mon Nov 28 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.3.12-alt10
- 4.3-12

* Thu Nov 24 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.3.11-alt9
- pve-container 1.0-84

* Wed Nov 23 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.3.11-alt8
- 4.3-11
- pve-container 1.0-83
- pve-ha-manager 1.0-37
- qemu-server 4.0-96

* Fri Oct 21 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.3.6-alt7
- 4.3-6
- qemu-server 4.0-92

* Sun Oct 09 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.3.3-alt6
- 4.3-3
- qemu-server 4.0-91
- pve-firewall 2.0-31

* Mon Oct 03 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.2.23-alt5
- qemu-server 4.0-89
- pve-container 1.0-78

* Mon Sep 26 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.2.23-alt4
- requires pve-docs

* Thu Sep 22 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.2.23-alt3
- 4.2-23
- pve-container 1.0-75

* Wed Sep 21 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.2.21-alt2
- added support altlinux container

* Mon Sep 19 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.2.21-alt1
- 4.2-21
- pve-container 1.0-74
- pve-firewall 2.0-30
- pve-ha-manager 1.0-35
- qemu-server 4.0-88

* Mon Sep 05 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.2.18-alt9
- Network Device: replace rate limit MB/s to MBit/s

* Mon Aug 22 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.2.18-alt8
- 4.2-18
- pve-container 1.0-73
- pve-ha-manager 1.0-33
- qemu-server 4.0-85

* Fri Jul 08 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.2.16-alt7
- 4.2-16
- pve-ha-manager 1.0-32

* Tue Jun 28 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.2.15-alt6
- pve-container 1.0-70

* Sun Jun 26 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.2.15-alt5
- pve-container: requires pve-lxc

* Tue Jun 21 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.2.15-alt4
- pve-manager 4.2-15
- qemu-server 4.0-83

* Wed Jun 15 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.2.14-alt3
- 4.2-14

* Tue Jun 07 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.2.11-alt2
- rebuild

* Mon Jun 06 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.2.11-alt1
- 4.2-11

* Mon Feb 08 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.1.10-alt1
- update version

* Thu Dec 10 2015 Valery Inozemtsev <shrek@altlinux.ru> 4.0.64-alt1
- initial release
