# SPDX-License-Identifier: GPL-2.0-only
%define _unpackaged_files_terminate_build 1

# Based on dkms.spec from the source.

Summary: Dynamic Kernel Module Support Framework
Name: dkms
Version: 3.5.3
Release: alt1
License: GPL-2.0-or-later
Group: System/Kernel and hardware
Url: https://github.com/dell/dkms
Vcs: https://github.com/dell/dkms.git
# PR: https://www.dell.com/downloads/global/power/1q04-ler.pdf

Source0: %name-%version.tar
Patch: %name-%version-%release.patch
BuildRequires(pre): lsb-release
BuildRequires(pre): rpm-build-kernel

%filter_from_requires /\(debconf\|python\|dpkg\|lsb\|systemd\|module-init-tools\|\/etc\/sysconfig\/kernel\)/d

%description
The framework for the Dynamic Kernel Module Support (DKMS) method
for installing module RPMS as originally developed by Dell.

%package checkinstall
Summary: Checkinstall for dkms
Group: Development/Other
BuildArch: noarch
Requires(pre): %name = %EVR
Requires: /proc
%if 0%{?kernel_latest:1}
Requires: kernel-%kernel_latest
Requires: kernel-headers-modules-%kernel_latest
%else
Requires: kernel > 5.7
Requires: kernel-headers-modules-un-def
%endif
Requires: rpm-build

%description checkinstall
Run checkinstall tests for dkms.

%prep
%setup
%patch -p1

%build
echo "enable dkms.service" > dkms.preset

%install
%makeinstall_std SYSTEMD=%_unitdir install-redhat

# Install triggers.
rm -rf %buildroot%_sysconfdir/kernel

install -Dpm 755 debian_kernel_postinst.d %buildroot%_libexecdir/dkms/postinst
install -Dpm 755 dkms_autoinstaller %buildroot%_libexecdir/dkms/dkms_autoinstaller

# '9' to make it run before boot_kernel.filetrigger for prerm
install -p -m755 -D .gear/dkms.filetrigger %buildroot%_rpmlibdir/9dkms.filetrigger

# Bundled (in 2009) lsb_release is too old for ALT.
install -p /usr/bin/lsb_release %buildroot%prefix/lib/dkms/

# Rename sysv service name for consistency, otherwise post_service,
# and preun_service will not work properly.
install -Dp dkms_autoinstaller %buildroot%_initdir/dkms

install -D -p -m644 dkms.preset %buildroot%_presetdir/30-dkms.preset

# Fix daemon executable in service file
subst 's|%buildroot||' %buildroot%_unitdir/dkms.service %buildroot%_initdir/dkms %buildroot%_libexecdir/dkms/postinst %buildroot%_libexecdir/dkms/dkms_autoinstaller

# Remove kernel hook because we use rpm filetrigger
rm -f %buildroot%_libexecdir/kernel/install.d/*.install

%post
%post_service dkms

%preun
%preun_service dkms

%pre checkinstall
set -e -o pipefail
PS4=$'\n+ '
khdr=$(rpm -qa kernel-headers-modules-\* | sort -V | tail -1)
khdr=${khdr#kernel-headers-modules-}
khdr=${khdr%%.*}
krel=${khdr##*-}
kver=${khdr%%-*}
kver=${kver##*-}
kflv=${khdr%%-*-*}
kver=$kver-$kflv-$krel

set -x
dkms add %_defaultdocdir/%name-%version/test/dkms_test-1.0/dkms.conf
    dkms status | grep added || exit 1
dkms build	 --verbose --kernelver=$kver dkms_test/1.0
    dkms status | grep built || exit 1
dkms install	 --verbose --kernelver=$kver dkms_test/1.0
    dkms status | grep installed || exit 1
    modinfo /lib/modules/$kver/kernel/extra/dkms_test.ko*
dkms uninstall	 --verbose --kernelver=$kver dkms_test/1.0
    ! test -e /lib/modules/$kver/kernel/extra/dkms_test.ko*
dkms unbuild	 --verbose --kernelver=$kver dkms_test/1.0

dkms autoinstall --verbose --kernelver=$kver dkms_test/1.0
    modinfo /lib/modules/$kver/kernel/extra/dkms_test.ko*
dkms remove	 --verbose --kernelver=$kver dkms_test/1.0
   dkms status | grep . && exit 1
   ! test -e /lib/modules/$kver/kernel/extra/dkms_test.ko*

# Test filetrigger.
dkms add %_defaultdocdir/%name-%version/test/dkms_test-1.0/dkms.conf
find /boot | /usr/lib/rpm/9dkms.filetrigger
dkms status | grep installed
dkms remove --all dkms_test/1.0

rm -rf /usr/src/dkms_test-1.0

%files
%doc README.md test
%config(noreplace) %_sysconfdir/dkms
%_sbindir/dkms
%_initdir/dkms
%_unitdir/dkms.service
%_presetdir/*dkms.preset
%_libexecdir/dkms
%_rpmlibdir/*dkms.filetrigger
%_localstatedir/dkms
%_man8dir/dkms.8*
%_datadir/bash-completion/completions/dkms
%_datadir/zsh/site-functions/_dkms
%_libexecdir/rpm/macros.d/macros.dkms

%files checkinstall

%changelog
* Wed Dec 30 2026 Andrey Cherepanov <cas@altlinux.org> 3.5.3-alt1
- New version.

* Thu Dec 24 2026 Andrey Cherepanov <cas@altlinux.org> 3.5.2-alt1
- New version.

* Wed Dec 09 2026 Andrey Cherepanov <cas@altlinux.org> 3.5.1-alt1
- New version.

* Thu Nov 12 2026 Andrey Cherepanov <cas@altlinux.org> 3.4.5-alt1
- New version.

* Mon Oct 05 2026 Andrey Cherepanov <cas@altlinux.org> 3.4.4-alt1
- New version.

* Mon Aug 17 2026 Andrey Cherepanov <cas@altlinux.org> 3.4.3-alt1
- New version.

* Tue Jul 21 2026 Andrey Cherepanov <cas@altlinux.org> 3.4.2-alt1
- New version.

* Sat May 09 2026 Andrey Cherepanov <cas@altlinux.org> 3.4.1-alt1
- New version.

* Mon Mar 23 2026 Andrey Cherepanov <cas@altlinux.org> 3.4.0-alt1
- New version.

* Tue Nov 04 2025 Andrey Cherepanov <cas@altlinux.org> 3.3.0-alt1
- New version.

* Fri Sep 12 2025 Andrey Cherepanov <cas@altlinux.org> 3.2.2-alt1
- New version.

* Mon May 12 2025 Andrey Cherepanov <cas@altlinux.org> 3.2.1-alt1
- New version.

* Thu May 08 2025 Andrey Cherepanov <cas@altlinux.org> 3.2.0-alt1
- New version.

* Sat Apr 12 2025 Andrey Cherepanov <cas@altlinux.org> 3.1.8-alt1
- New version.

* Sat Apr 05 2025 Andrey Cherepanov <cas@altlinux.org> 3.1.7-alt1
- New version.

* Tue Mar 11 2025 Andrey Cherepanov <cas@altlinux.org> 3.1.6-alt1
- New version.

* Fri Jan 31 2025 Andrey Cherepanov <cas@altlinux.org> 3.1.5-alt1
- New version.

* Fri Dec 20 2024 Andrey Cherepanov <cas@altlinux.org> 3.1.4-alt1
- New version.

* Thu Dec 05 2024 Vitaly Chikunov <vt@altlinux.org> 3.1.3-alt2
- Fix filetrigger (postinst) invocation.
- spec: Add filetrigger test in checkinstall.

* Mon Dec 02 2024 Andrey Cherepanov <cas@altlinux.org> 3.1.3-alt1
- New version.

* Thu Nov 28 2024 Andrey Cherepanov <cas@altlinux.org> 3.1.2-alt1
- New version.

* Sat Nov 02 2024 Vitaly Chikunov <vt@altlinux.org> 3.1.1-alt3
- spec: Make checkinstall more portable between branches.

* Thu Oct 31 2024 Vitaly Chikunov <vt@altlinux.org> 3.1.1-alt2
- Remove dependence on kernel-image-un-def.

* Tue Oct 22 2024 Andrey Cherepanov <cas@altlinux.org> 3.1.1-alt1
- New version.

* Thu Oct 03 2024 Andrey Cherepanov <cas@altlinux.org> 3.1.0-alt1
- New version.

* Thu Mar 07 2024 Andrey Cherepanov <cas@altlinux.org> 3.0.13-alt1
- New version.

* Tue Sep 26 2023 Andrey Cherepanov <cas@altlinux.org> 3.0.12-alt1
- New version.

* Sun Apr 30 2023 Andrey Cherepanov <cas@altlinux.org> 3.0.11-alt1
- New version.

* Wed Apr 05 2023 Andrey Cherepanov <cas@altlinux.org> 3.0.10-alt1
- New version returned to Sisyphus.
- Changed packager.

* Fri Oct 09 2020 Vitaly Chikunov <vt@altlinux.org> 2.8.3-alt4
- Optimize dkms.filetrigger un/install logic.

* Fri Oct 09 2020 Vitaly Chikunov <vt@altlinux.org> 2.8.3-alt3
- Make checkinstall work outside of hasher.
- Optimize dkms.filetrigger.

* Tue Sep 29 2020 Vitaly Chikunov <vt@altlinux.org> 2.8.3-alt2
- spec: Remove dependence on /etc/sysconfig/kernel.

* Wed Sep 02 2020 Vitaly Chikunov <vt@altlinux.org> 2.8.3-alt1
- First import to ALT.
