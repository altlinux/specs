%define rname ansible

Name: ansible-core
Summary: A radically simple IT automation system
Version: 2.22.1
Release: alt1

License: GPL-3.0
Group: System/Configuration/Other
URL: http://www.ansible.com

Source0: %rname-%version.tar
Source1: apt_rpm.py
Source2: apt_repo.py
Source3: ansible.cfg

BuildArch: noarch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-six
BuildRequires: python3-module-setuptools
BuildRequires: asciidoc-a2x
BuildRequires: python3-module-jinja2
BuildRequires: python3-module-yaml
BuildRequires: python-modules-json
BuildRequires: python3-module-packaging
BuildRequires: python3-module-docutils
BuildRequires: python3-module-resolvelib
BuildRequires: python3-module-wheel

Requires: ca-certificates >= 2015.10.29
Requires: python3-module-ansible = %EVR
%py3_requires paramiko
%py3_requires resolvelib
%py3_requires yaml

# Skip findreq on all modules:
%add_findreq_skiplist %python3_sitelibdir/%rname/modules/*
%add_findreq_skiplist %python3_sitelibdir/%rname/plugins/*
%add_findreq_skiplist %python3_sitelibdir/%rname/module_utils/ansible_tower.py

%filter_from_requires /python3(ansible\./d
%filter_from_requires /yum/d

Conflicts: ansible < 8.0.0

%description
Ansible is a radically simple model-driven configuration management,
multi-node deployment, and remote task execution system. Ansible works
over SSH and does not require any software or daemons to be installed
on remote nodes. Extension modules can be written in any language and
are transferred to managed machines automatically.

%package -n python3-module-ansible
Summary: Python module for %name
Group: Development/Python3
Requires: python3(passlib)

%description -n python3-module-ansible
%summary.

%prep
%setup -n %rname-%version
grep -Rl '^#!.*python$' * | xargs subst 's|^#!.*python$|#!%__python3|'
cp %SOURCE1 lib/ansible/modules/apt_rpm.py
cp %SOURCE2 lib/ansible/modules/apt_repo.py

%build
%pyproject_build

%install
%pyproject_install
install -Dpm 0644 %SOURCE3 %buildroot%_sysconfdir/%rname/ansible.cfg
touch %buildroot%_sysconfdir/%rname/hosts

# Remove tests
rm -f %buildroot%_bindir/ansible-test
rm -rf %buildroot%python3_sitelibdir/ansible_test

%files
%doc README.md changelogs/CHANGELOG-v*.rst
%_bindir/%{rname}*
%config(noreplace) %_sysconfdir/%rname

%files -n python3-module-ansible
%python3_sitelibdir/%{rname}*

%changelog
* Sun Dec 06 2026 Andrey Cherepanov <cas@altlinux.org> 2.22.1-alt1
- New version (fixes: CVE-2026-130644).

* Fri Nov 13 2026 Andrey Cherepanov <cas@altlinux.org> 2.22.0-alt2
- Required python3-module-ansible with same version (ALT #61465).

* Fri Nov 06 2026 Andrey Cherepanov <cas@altlinux.org> 2.22.0-alt1
- New version (fixes: CVE-2026-89091, CVE-2026-105929, CVE-2026-11332).

* Sun Oct 11 2026 Andrey Cherepanov <cas@altlinux.org> 2.21.5-alt1
- New version.

* Mon Sep 21 2026 Andrey Cherepanov <cas@altlinux.org> 2.21.4-alt1
- New version.

* Fri Aug 14 2026 Andrey Cherepanov <cas@altlinux.org> 2.21.3-alt1
- New version.

* Thu Jul 16 2026 Andrey Cherepanov <cas@altlinux.org> 2.21.2-alt1
- New version.

* Tue Jun 23 2026 Andrey Cherepanov <cas@altlinux.org> 2.21.1-alt1
- New version (fixes: CVE-2026-11332).

* Sun May 31 2026 Andrey Cherepanov <cas@altlinux.org> 2.21.0-alt2
- Update apt_repo and apt-rpm modules from
  python3-module-ansible-collections-13.0.2.

* Fri May 22 2026 Andrey Cherepanov <cas@altlinux.org> 2.21.0-alt1
- New version.

* Fri Apr 24 2026 Andrey Cherepanov <cas@altlinux.org> 2.20.5-alt1
- New version.

* Mon Mar 30 2026 Andrey Cherepanov <cas@altlinux.org> 2.20.4-alt1
- New version.

* Wed Mar 04 2026 Andrey Cherepanov <cas@altlinux.org> 2.20.3-alt1
- New version.

* Thu Feb 05 2026 Andrey Cherepanov <cas@altlinux.org> 2.20.2-alt1
- New version.

* Sat Dec 13 2025 Andrey Cherepanov <cas@altlinux.org> 2.20.1-alt1
- New version.

* Sat Nov 08 2025 Andrey Cherepanov <cas@altlinux.org> 2.20.0-alt1
- New version.

* Fri Oct 10 2025 Andrey Cherepanov <cas@altlinux.org> 2.19.3-alt1
- New version.
- package_facts: fixed get binary RPM data (ALT #55884).

* Wed Sep 24 2025 Andrey Cherepanov <cas@altlinux.org> 2.19.2-alt1
- New version.

* Wed Aug 27 2025 Andrey Cherepanov <cas@altlinux.org> 2.19.1-alt1
- New version.

* Fri Jul 18 2025 Andrey Cherepanov <cas@altlinux.org> 2.18.7-alt1
- New version.

* Mon Jun 23 2025 Andrey Cherepanov <cas@altlinux.org> 2.18.6-alt2
- Required python3-module-passlib (ALT #54892).

* Sat May 24 2025 Andrey Cherepanov <cas@altlinux.org> 2.18.6-alt1
- New version.

* Mon Apr 28 2025 Andrey Cherepanov <cas@altlinux.org> 2.18.5-alt1
- New version.
- Added security fix information for ansible 2.18.x.

* Fri Mar 28 2025 Andrey Cherepanov <cas@altlinux.org> 2.18.4-alt1
- New version.

* Thu Feb 27 2025 Andrey Cherepanov <cas@altlinux.org> 2.18.3-alt1
- New version.

* Sat Feb 01 2025 Andrey Cherepanov <cas@altlinux.org> 2.18.2-alt1
- New version.

* Mon Dec 16 2024 Andrey Cherepanov <cas@altlinux.org> 2.18.1-alt2
- update ansible-galaxy resolvelib requirement to >= 0.5.3, < 2.0.0 (#84218)

* Sat Dec 07 2024 Andrey Cherepanov <cas@altlinux.org> 2.18.1-alt1
- New version.
- Security fixes:
  + CVE-2024-11079: Templating will not prefer AnsibleUnsafe when a variable is referenced via hostvars

* Sun Nov 17 2024 Andrey Cherepanov <cas@altlinux.org> 2.18.0-alt1
- New version.
- Security fixes:
  + CVE-2024-8775 include_vars action - Ensure that result masking is correctly requested when vault-encrypted files are read
  + CVE-2024-9902 user action won't allow ssh-keygen, chown and chmod to run on existing ssh public key file, avoiding traversal on existing symlinks

* Sun Oct 13 2024 Andrey Cherepanov <cas@altlinux.org> 2.17.5-alt1
- New version.

* Tue Sep 24 2024 Andrey Cherepanov <cas@altlinux.org> 2.17.4-alt1
- New version.

* Thu Aug 15 2024 Alexey Shabalin <shaba@altlinux.org> 2.17.3-alt1
- New version.

* Tue Jun 11 2024 Andrey Cherepanov <cas@altlinux.org> 2.17.0-alt1
- New version.

* Sun Apr 21 2024 Andrey Cherepanov <cas@altlinux.org> 2.16.6-alt1
- New version.

* Mon Apr 01 2024 Andrey Cherepanov <cas@altlinux.org> 2.16.5-alt1
- New version.

* Mon Mar 04 2024 Andrey Cherepanov <cas@altlinux.org> 2.16.4-alt1
- New version.

* Fri Feb 02 2024 Andrey Cherepanov <cas@altlinux.org> 2.16.3-alt1
- New version.
- Security fixes:
  + CVE-2024-0690: Address issue where ANSIBLE_NO_LOG was ignored

* Wed Dec 13 2023 Andrey Cherepanov <cas@altlinux.org> 2.16.2-alt1
- New version.

* Mon Dec 11 2023 Andrey Cherepanov <cas@altlinux.org> 2.16.1-alt1
- New version.
- Update apt_repo and apt_rpm from community.general 8.1.0 (ALT #48091).
- Security fixes:
  + CVE-2023-5764: Ansible template injection vulnerability

* Fri Dec 01 2023 Andrey Cherepanov <cas@altlinux.org> 2.16.0-alt2
- Excluded python3 library to python3-module-ansible.
- Fixed build with ansible from python3-module-ansible-collections.

* Thu Nov 09 2023 Andrey Cherepanov <cas@altlinux.org> 2.16.0-alt1
- New version.
- Security fixes:
  + CVE-2023-5115: An absolute path traversal attack existed

* Sun Oct 15 2023 Andrey Cherepanov <cas@altlinux.org> 2.15.5-alt1
- New version.

* Thu Sep 14 2023 Andrey Cherepanov <cas@altlinux.org> 2.15.4-alt1
- New version.

* Sat Aug 19 2023 Andrey Cherepanov <cas@altlinux.org> 2.15.3-alt1
- New version.

* Fri Jul 21 2023 Andrey Cherepanov <cas@altlinux.org> 2.15.2-alt1
- New version.

* Sat Jun 24 2023 Andrey Cherepanov <cas@altlinux.org> 2.15.1-alt1
- New version.

* Wed May 24 2023 Andrey Cherepanov <cas@altlinux.org> 2.15.0-alt1
- New version.
- Built using pyproject_* macroses.
- Upstream removed man pages.

* Fri Apr 28 2023 Andrey Cherepanov <cas@altlinux.org> 2.14.5-alt1
- New version.

* Fri Mar 31 2023 Andrey Cherepanov <cas@altlinux.org> 2.14.4-alt1
- New version.

* Fri Mar 03 2023 Andrey Cherepanov <cas@altlinux.org> 2.14.3-alt3
- ansible-galaxy requires python3(resolvelib).

* Thu Mar 02 2023 Andrey Cherepanov <cas@altlinux.org> 2.14.3-alt2
- Added support for python3-module-resolvelib 0.9.0 (ALT #44728).

* Thu Mar 02 2023 Andrey Cherepanov <cas@altlinux.org> 2.14.3-alt1
- New version.
- Real removed ansible-test (ALT #45456).
- Update apt_rpm from PR #5867.

* Wed Feb 22 2023 Andrey Cherepanov <cas@altlinux.org> 2.14.2-alt2
- Remove ansible-test executable.

* Wed Feb 01 2023 Andrey Cherepanov <cas@altlinux.org> 2.14.2-alt1
- New version.

* Sat Jan 21 2023 Andrey Cherepanov <cas@altlinux.org> 2.14.1-alt2
- Add clean and upgrade to apt_rpm.

* Thu Dec 08 2022 Andrey Cherepanov <cas@altlinux.org> 2.14.1-alt1
- New version.

* Fri Nov 18 2022 Andrey Cherepanov <cas@altlinux.org> 2.14.0-alt1
- New version.
- Removed ansible_test module.

* Sat Nov 12 2022 Daniel Zagaynov <kotopesutility@altlinux.org> 2.13.2-alt1.1
- NMU:
    + Removed %%add_python3_req_skip __main__ due to new rpm-build-python3.
    + Used %%add_python3_self_prov_path to skip self-provides from dependencies.

* Tue Jul 19 2022 Andrey Cherepanov <cas@altlinux.org> 2.13.2-alt1
- New version.

* Tue Jun 21 2022 Andrey Cherepanov <cas@altlinux.org> 2.13.1-alt1
- New version.

* Sun May 29 2022 Andrey Cherepanov <cas@altlinux.org> 2.13.0-alt1
- New version.

* Tue Apr 26 2022 Andrey Cherepanov <cas@altlinux.org> 2.12.5-alt1
- New version.

* Thu Mar 31 2022 Andrey Cherepanov <cas@altlinux.org> 2.12.4-alt1
- New version.

* Thu Mar 03 2022 Andrey Cherepanov <cas@altlinux.org> 2.12.3-alt1
- New version.

* Fri Feb 04 2022 Andrey Cherepanov <cas@altlinux.org> 2.12.2-alt1
- New version.

* Fri Dec 10 2021 Andrey Cherepanov <cas@altlinux.org> 2.12.1-alt1
- New version.

* Tue Dec 07 2021 Slava Aseev <ptrnine@altlinux.org> 2.12.0-alt2
- Prohibit pkg5 usage (see bug #41494)

* Tue Nov 09 2021 Andrey Cherepanov <cas@altlinux.org> 2.12.0-alt1
- New version.
- Add apt_repo and apt_rpm from community-general-4.0.0.

* Thu Oct 28 2021 Andrey Cherepanov <cas@altlinux.org> 2.11.6-alt1
- New version.
- Rename to ansible-core.

* Thu Oct 01 2020 Andrey Cherepanov <cas@altlinux.org> 2.10.1-alt1
- New version.
- Return module apt_rpm moved to comunnity by upstream.
- Fix License tag according to SPDX.

* Wed Jul 08 2020 Andrey Cherepanov <cas@altlinux.org> 2.9.10-alt1
- 2.9.10
- Fixes:
  + CVE-2020-10691
  + CVE-2019-14858
  + CVE-2019-10156
  + CVE-2019-10206
- Change maintainer and group

* Sun May 31 2020 Alexey Shabalin <shaba@altlinux.org> 2.8.12-alt1
- 2.8.12
- Fixes:
  + CVE-2020-1733
  + CVE-2020-1735
  + CVE-2020-1737
  + CVE-2020-1739
  + CVE-2020-1740
  + CVE-2020-1746

* Thu Mar 12 2020 Alexey Shabalin <shaba@altlinux.org> 2.8.10-alt1
- 2.8.10
- Fixes:
  + CVE-2019-14846
  + CVE-2019-14856
  + CVE-2019-14864
  + CVE-2019-14904
  + CVE-2019-14905

* Thu Sep 12 2019 Grigory Ustinov <grenka@altlinux.org> 2.8.4-alt2
- Transfer ansible on python3.

* Tue Sep  3 2019 Terechkov Evgenii <evg@altlinux.org> 2.8.4-alt1
- 2.8.4 (ALT#36899)

* Fri Jun 14 2019 Terechkov Evgenii <evg@altlinux.org> 2.7.11-alt1
- 2.7.11

* Tue Apr 30 2019 Terechkov Evgenii <evg@altlinux.org> 2.7.10-alt1
- 2.7.10
- Add python-module-docutils in BR: to build on e2k (patch by mike@)

* Thu Feb 21 2019 Terechkov Evgenii <evg@altlinux.org> 2.7.7-alt1
- 2.7.7

* Fri Jan 11 2019 Mikhail Gordeev <obirvalger@altlinux.org> 2.7.4-alt2
- Fix cheksum calculation to work with python3

* Wed Dec 12 2018 Terechkov Evgenii <evg@altlinux.org> 2.7.4-alt1
- 2.7.4

* Tue Oct 23 2018 Terechkov Evgenii <evg@altlinux.org> 2.7.0-alt1
- 2.7.0 (ALT#35540)

* Mon Oct 22 2018 Terechkov Evgenii <evg@altlinux.org> 2.6.6-alt1
- 2.6.6

* Fri Oct 12 2018 Terechkov Evgenii <evg@altlinux.org> 2.6.5-alt1
- 2.6.5

* Wed Aug 29 2018 Terechkov Evgenii <evg@altlinux.org> 2.6.3-alt1
- 2.6.3

* Thu Aug 16 2018 Terechkov Evgenii <evg@altlinux.org> 2.6.2-alt1
- 2.6.2 (ALT#35245)

* Wed May  2 2018 Terechkov Evgenii <evg@altlinux.org> 2.5.2-alt1
- 2.5.2

* Thu Apr 26 2018 Terechkov Evgenii <evg@altlinux.org> 2.5.1-alt1
- 2.5.1 (ALT#34791)

* Thu Feb  1 2018 Terechkov Evgenii <evg@altlinux.org> 2.4.0.0-alt2
- Fix build (lost json module)

* Sun Oct  8 2017 Terechkov Evgenii <evg@altlinux.org> 2.4.0.0-alt1
- 2.4.0.0-1 (ALT#33908)

* Wed Mar 29 2017 Terechkov Evgenii <evg@altlinux.org> 2.2.2.0-alt1
- 2.2.2.0-1 (ALT#32709)

* Tue May 31 2016 Terechkov Evgenii <evg@altlinux.org> 2.0.2.0-alt2
- Add requires to be out-of-box usable

* Wed May 11 2016 Terechkov Evgenii <evg@altlinux.org> 2.0.2.0-alt1
- 2.0.2.0-1

* Mon Feb 15 2016 Terechkov Evgenii <evg@altlinux.org> 2.0.0.1-alt2
- ca-certificates-2015.10.29 and up contains /etc/pki/tls/certs/ca-bundle.crt (symlink to /usr/share/ca-certificates/ca-bundle.crt)

* Sat Feb 13 2016 Terechkov Evgenii <evg@altlinux.org> 2.0.0.1-alt1
- 2.0.0.1

* Mon Nov 16 2015 Terechkov Evgenii <evg@altlinux.org> 1.9.4-alt2
- README.ALT added with distro-specific notes

* Tue Oct 20 2015 Terechkov Evgenii <evg@altlinux.org> 1.9.4-alt1
- 1.9.4

* Sat Jun 27 2015 Terechkov Evgenii <evg@altlinux.org> 1.9.2-alt1
- 1.9.2 (ALT#30995)

* Sat Feb 28 2015 Terechkov Evgenii <evg@altlinux.org> 1.8.4-alt1
- 1.8.4

* Fri Jan  2 2015 Terechkov Evgenii <evg@altlinux.org> 1.8.2-alt2
- Fix modules location (ALT#30619)
- Drop default hosts file (see examples/hosts, ALT#30620)

* Sun Dec  7 2014 Terechkov Evgenii <evg@altlinux.org> 1.8.2-alt1
- 1.8.2

* Sat Nov 29 2014 Terechkov Evgenii <evg@altlinux.org> 1.8.1-alt1
- 1.8.1

* Tue Oct 21 2014 Terechkov Evgenii <evg@altlinux.org> 1.7.2-alt1
- 1.7.2

* Thu Aug 21 2014 Terechkov Evgenii <evg@altlinux.org> 1.7.1-alt1
- 1.7.1

* Sat Aug  9 2014 Terechkov Evgenii <evg@altlinux.org> 1.7.0-alt2
- Oops, apt-rpm module renamed to apt_rpm (update your playbooks!)

* Fri Aug  8 2014 Terechkov Evgenii <evg@altlinux.org> 1.7.0-alt1
- 1.7.0

* Sat Jul 26 2014 Terechkov Evgenii <evg@altlinux.org> 1.6.8-alt1
- 1.6.8
- CVE-2014-4966 and CVE-2014-4967 fixed in v1.6.7


* Sun Jun  1 2014 Terechkov Evgenii <evg@altlinux.org> 1.6.2-alt1
- 1.6.2

* Fri May 23 2014 Terechkov Evgenii <evg@altlinux.org> 1.6.1-alt2
- Relax suds module requirement

* Wed May 21 2014 Terechkov Evgenii <evg@altlinux.org> 1.6.1-alt1
- 1.6.1

* Tue Apr 22 2014 Terechkov Evgenii <evg@altlinux.org> 1.5.5-alt1
- 1.5.5

* Tue Apr  8 2014 Terechkov Evgenii <evg@altlinux.org> 1.5.4-alt2
- Fix for apt-rpm module (changed run_command behavior)

* Wed Apr  2 2014 Terechkov Evgenii <evg@altlinux.org> 1.5.4-alt1
- 1.5.4

* Tue Apr  1 2014 Terechkov Evgenii <evg@altlinux.org> 1.5.3-alt1
- 1.5.3

* Fri Mar 14 2014 Terechkov Evgenii <evg@altlinux.org> 1.5.0-alt2
- Revert wrongly patched files to tag v1.5.0

* Wed Mar  5 2014 Terechkov Evgenii <evg@altlinux.org> 1.5.0-alt1
- 1.5.0 (ALT #29865)

* Sun Jan 19 2014 Terechkov Evgenii <evg@altlinux.org> 1.4.4-alt2
- apt-rpm: Properly detect rpm packages installation/upgrade.

* Sun Jan 12 2014 Terechkov Evgenii <evg@altlinux.org> 1.4.4-alt1
- 1.4.4

* Mon Dec 30 2013 Terechkov Evgenii <evg@altlinux.org> 1.4.3-alt3
- Fix in apt-rpm module (upgrade installed packages as documented)

* Sun Dec 29 2013 Terechkov Evgenii <evg@altlinux.org> 1.4.3-alt2
- apt-rpm module added

* Sun Dec 29 2013 Terechkov Evgenii <evg@altlinux.org> 1.4.3-alt1
- 1.4.3

* Sun Dec  1 2013 Terechkov Evgenii <evg@altlinux.org> 1.4.1-alt1
- 1.4.1

* Tue Nov 26 2013 Terechkov Evgenii <evg@altlinux.org> 1.4.0-alt1
- 1.4.0

* Mon Nov 11 2013 Terechkov Evgenii <evg@altlinux.org> 1.3.4-alt1
- 1.3.4

* Tue Oct  8 2013 Terechkov Evgenii <evg@altlinux.org> 1.3.3-alt1
- 1.3.3

* Sun Sep 29 2013 Terechkov Evgenii <evg@altlinux.org> 1.3.2-alt1
- 1.3.2
