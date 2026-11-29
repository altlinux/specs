Summary: SELinux policy configuration
Name: selinux-policy
# The old ALT package used the Fedora policy version (3.11.1).
Epoch: 1
Version: 2.20260922
Release: alt1
License: GPLv2+
Group: System/Base
Url: https://github.com/SELinuxProject/refpolicy
Source: %name-%version.tar
Source1: selinux-autorelabel
Source2: selinux-autorelabel.service
BuildArch: noarch

Requires: %_sbindir/restorecon
Conflicts: selinux-policy-alt
BuildRequires: checkpolicy >= 3.9
BuildRequires: libsepol-utils >= 3.9
BuildRequires: policycoreutils >= 3.9
BuildRequires: python3-base >= 3.10
BuildRequires: python3-module-selinux
BuildRequires: gawk m4 make rpm-build-python3

%description
SELinux Reference Policy for ALT Linux.

%package targeted
Summary: SELinux Reference Policy with MCS
Group: System/Base
Requires: %name = %epoch:%version-%release
Requires(post): policycoreutils >= 3.9
Provides: %name-base = %epoch:%version-%release

%description targeted
Modular SELinux Reference Policy with Multi-Category Security (MCS).

%package mls
Summary: SELinux Reference Policy with MLS
Group: System/Base
Requires: %name = %epoch:%version-%release
Requires(post): policycoreutils >= 3.9
Provides: %name-base = %epoch:%version-%release

%description mls
Modular SELinux Reference Policy with Multi-Level Security (MLS).

%package devel
Summary: SELinux policy development headers
Group: Development/Other
Requires: %name = %epoch:%version-%release
Requires: checkpolicy gawk m4 make policycoreutils

%description devel
Headers and Makefile for building local SELinux policy modules.

%package doc
Summary: SELinux policy documentation
Group: Documentation
BuildArch: noarch

%description doc
SELinux Reference Policy documentation and example module sources.

%prep
%setup -q
[ "$(cat VERSION)" = %version ]
# libsepol 3.9 appends '*' twice on the PP -> CIL -> kernel path; '/**' misses '/'.
# Keep genfscon prefix matching until the modular toolchain preserves these paths.
sed -i '/^policycap genfs_seclabel_wildcard;$/d' policy/policy_capabilities
cp -a . ../%name-%version-mls

%build
make NAME=targeted TYPE=mcs WERROR=y bare
make NAME=targeted TYPE=mcs WERROR=y conf
make NAME=targeted TYPE=mcs WERROR=y
pushd ../%name-%version-mls
make NAME=mls TYPE=mls WERROR=y bare
make NAME=mls TYPE=mls WERROR=y conf
make NAME=mls TYPE=mls WERROR=y
popd

%install
make NAME=targeted TYPE=mcs WERROR=y DESTDIR=%buildroot PKGNAME=%name-%version \
	install install-headers install-docs
make -C ../%name-%version-mls NAME=mls TYPE=mls WERROR=y DESTDIR=%buildroot \
	install install-headers
install -D -m 0644 support/Makefile.devel %buildroot%_datadir/selinux/devel/Makefile

install -D -m 0755 %SOURCE1 %buildroot%_libexecdir/selinux/selinux-autorelabel
install -D -m 0644 %SOURCE2 %buildroot%_unitdir/selinux-autorelabel.service
install -d %buildroot%_unitdir/sysinit.target.wants
ln -s ../selinux-autorelabel.service %buildroot%_unitdir/sysinit.target.wants/

# ALT's NetworkManager 50-ntp hook moves a temporary inode over chrony.conf.
install -d %buildroot%_unitdir/chronyd.service.d
cat > %buildroot%_unitdir/chronyd.service.d/selinux.conf <<'EOF'
[Service]
ExecStartPre=+%_sbindir/restorecon /etc/chrony.conf
EOF

# libsemanage populates these locations when the profile is installed.
for profile in targeted mls; do
	install -d %buildroot%_sysconfdir/selinux/$profile/policy \
		%buildroot%_sharedstatedir/selinux/$profile
done
cat > %buildroot%_sysconfdir/selinux/config <<'EOF'
SELINUX=permissive
SELINUXTYPE=targeted
EOF
install -d %buildroot%_sysconfdir/sysconfig
ln -s ../selinux/config %buildroot%_sysconfdir/sysconfig/selinux

%check
make NAME=targeted TYPE=mcs WERROR=y SETFILES=%_sbindir/setfiles validate
make -C ../%name-%version-mls NAME=mls TYPE=mls WERROR=y SETFILES=%_sbindir/setfiles validate

%post targeted
semodule --noreload --store targeted --priority 100 --install %_datadir/selinux/targeted/*.pp

%post mls
semodule --noreload --store mls --priority 100 --install %_datadir/selinux/mls/*.pp

%files
%dir %_libexecdir/selinux
%_libexecdir/selinux/selinux-autorelabel
%_unitdir/selinux-autorelabel.service
%_unitdir/sysinit.target.wants/selinux-autorelabel.service
%_unitdir/chronyd.service.d/
%dir %_sysconfdir/selinux
%config(noreplace) %_sysconfdir/selinux/config
%_sysconfdir/sysconfig/selinux
%dir %_datadir/selinux
%dir %_sharedstatedir/selinux

%files targeted
%dir %_datadir/selinux/targeted
%_datadir/selinux/targeted/*.pp
%dir %_sysconfdir/selinux/targeted
%dir %_sysconfdir/selinux/targeted/policy
%config(noreplace) %_sysconfdir/selinux/targeted/contexts
%dir %_sharedstatedir/selinux/targeted

%files mls
%dir %_datadir/selinux/mls
%_datadir/selinux/mls/*.pp
%dir %_sysconfdir/selinux/mls
%dir %_sysconfdir/selinux/mls/policy
%config(noreplace) %_sysconfdir/selinux/mls/contexts
%dir %_sharedstatedir/selinux/mls

%files devel
%_datadir/selinux/devel
%dir %_datadir/selinux/targeted
%_datadir/selinux/targeted/include
%dir %_datadir/selinux/mls
%_datadir/selinux/mls/include

%files doc
%_datadir/doc/%name-%version

%changelog
* Thu Nov 26 2026 Anton Farygin <rider@altlinux.org> 1:2.20260922-alt1
- updated to upstream Reference Policy with ALT Linux support

* Fri Apr 25 2014 Led <led@altlinux.ru> 3.11.1-alt5
- updated BuildRequires

* Wed Mar 26 2014 Led <led@altlinux.ru> 3.11.1-alt4
- fixed symlinks at %%_sysconfdir
- updated POLICYVER

* Tue Oct 16 2012 Led <led@altlinux.ru> 3.11.1-alt3
- attempt to fix the %%postin script of selinux-policy package

* Fri Oct 12 2012 Led <led@altlinux.ru> 3.11.1-alt2
- update to Fedora's 3.11.1-36

* Fri Oct 12 2012 Led <led@altlinux.ru> 3.11.1-alt1
- build for ALTLinux based on Fedora's 3.11.1-32

* Wed May 23 2012 Mikhail Efremov <sem@altlinux.org> 2.20101213-alt1.fc3.9.13.1
- Don't generate context for gadgetfs and 9p
- Updated config/ from Fedora.
- logging_read_generic_logs: Allow link files read.
- allow auth_manage_shadow for local_login_t.
- Updated from Fedora git.

* Sat Oct 22 2011 Vitaly Kuznetsov <vitty@altlinux.ru> 2.20100610-alt6.fc3.9.10.1
- Rebuild with Python-2.7

* Mon Dec 27 2010 Mikhail Efremov <sem@altlinux.org> 2.20100610-alt6.fc3.9.10
- allow auth_manage_shadow for local_login_t.

* Fri Dec 03 2010 Mikhail Efremov <sem@altlinux.org> 2.20100610-alt5.fc3.9.10
- Fix context for /tmp/.private/*.
- procmail_t: allow read symlinks in var_t.
- postfix_local_t: allow read symlinks in var_t.
- Updated from FC git.

* Tue Nov 16 2010 Mikhail Efremov <sem@altlinux.org> 2.20100610-alt4.fc3.9.7
- ALT-specific changes.

* Mon Nov 01 2010 Mikhail Efremov <sem@altlinux.org> 2.20100610-alt3.fc3.9.7
- Temporary allow unconfined_domain for NetworkManager_t.
- ALT-specific changes.
- Updated from FC git.

* Tue Aug 03 2010 Mikhail Efremov <sem@altlinux.org> 2.20100610-alt3.fc3.8.3
- Request relabel on the next reboot if it is first installation.
- Drop setting context for root filesystem /dev/*
    (it is moved to fixfiles(8)).

* Tue Aug 03 2010 Mikhail Efremov <sem@altlinux.org> 2.20100610-alt2.fc3.8.3
- allow module_request for sshd_t
- loadkeys_t: allow read console
- Allow manage tmp dir for local_login_t and sshd_t
- set context for root filesystem /dev/* files

* Mon Jun 28 2010 Mikhail Efremov <sem@altlinux.org> 2.20100610-alt1.fc3.8.3
- ALT-specific fixes
- Update policies from FC

* Thu Mar 04 2010 Mikhail Efremov <sem@altlinux.org> 2.20091117.fc3.7.10-alt1
- initial build for ALT Linux
