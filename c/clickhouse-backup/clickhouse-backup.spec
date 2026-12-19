%global _unpackaged_files_terminate_build 1
ExcludeArch: %ix86
Name: clickhouse-backup
Version: 2.8.5
Release: alt1
Summary: Tool for easy ClickHouse backup and restore with cloud storages support
Group: Databases
License: MIT
Url: https://github.com/Altinity/clickhouse-backup
Source0: %name-%version.tar

ExclusiveArch: %go_arches
BuildRequires(pre): rpm-build-golang

%description
Tool for easy ClickHouse backup and restore with cloud storages support.

%prep
%setup

%build
export VERSION=%version
export COMMIT=eb63513b649f2709281ebb0ca70d6ae67b34ec4c
export BRANCH=altlinux

go build -ldflags " \
    -X main.version=$VERSION \
    -X main.commit=$COMMIT \
    -X main.branch=$BRANCH " \
    -o clickhouse-backup/clickhouse-backup \
    ./cmd/clickhouse-backup

%install
%__install -pDm0755 clickhouse-backup/clickhouse-backup %buildroot%_bindir/%name

# generation of the config file
%__install -pdm0750 %buildroot%_sysconfdir/%name
./clickhouse-backup/clickhouse-backup default-config > %buildroot%_sysconfdir/%name/config.yml

%files
%_bindir/%name
%dir %attr(0750,root,root) %_sysconfdir/%name
%attr(0640,root,root) %config(noreplace) %_sysconfdir/%name/config.yml

%changelog
* Sat Dec 19 2026 Anton Farygin <rider@altlinux.org> 2.8.5-alt1
- 2.8.3 -> 2.8.5

* Sat Oct 31 2026 Anton Farygin <rider@altlinux.org> 2.8.3-alt1
- 2.8.2 -> 2.8.3

* Thu Oct 22 2026 Anton Farygin <rider@altlinux.org> 2.8.2-alt1
- 2.8.1 -> 2.8.2

* Sun Oct 11 2026 Anton Farygin <rider@altlinux.org> 2.8.1-alt1
- 2.8.0 -> 2.8.1

* Wed Jul 22 2026 Anton Farygin <rider@altlinux.org> 2.8.0-alt1
- 2.7.3 -> 2.8.0

* Sat Jul 04 2026 Anton Farygin <rider@altlinux.org> 2.7.3-alt1
- 2.7.2 -> 2.7.3

* Thu Jun 11 2026 Anton Farygin <rider@altlinux.org> 2.7.2-alt1
- 2.7.0 -> 2.7.2

* Sun May 31 2026 Anton Farygin <rider@altlinux.org> 2.7.0-alt1
- 2.6.43 -> 2.7.0

* Mon Mar 09 2026 Anton Farygin <rider@altlinux.org> 2.6.43-alt1
- 2.6.42 -> 2.6.43

* Sun Feb 01 2026 Anton Farygin <rider@altlinux.org> 2.6.42-alt1
- 2.6.41 -> 2.6.42

* Mon Dec 08 2025 Anton Farygin <rider@altlinux.org> 2.6.41-alt1
- 2.6.39 -> 2.6.41

* Tue Oct 07 2025 Anton Farygin <rider@altlinux.com> 2.6.39-alt1
- 2.6.21 -> 2.6.39

* Fri May 30 2025 Anton Farygin <rider@altlinux.com> 2.6.21-alt1
- 2.6.16 -> 2.6.21

* Mon May 12 2025 Anton Farygin <rider@altlinux.com> 2.6.16-alt1
- 2.6.3 -> 2.6.16

* Wed Nov 20 2024 Anton Farygin <rider@altlinux.ru> 2.6.3-alt1
- 2.6.1 -> 2.6.3
- updated URL

* Mon Sep 23 2024 Anton Farygin <rider@altlinux.ru> 2.6.1-alt1
- 2.5.20 -> 2.6.1

* Tue Jul 09 2024 Anton Farygin <rider@altlinux.ru> 2.5.20-alt1
- 2.5.15 -> 2.5.20

* Tue Jun 25 2024 Anton Farygin <rider@altlinux.ru> 2.5.15-alt1
- 2.5.6 -> 2.5.15

* Fri May 03 2024 Anton Farygin <rider@altlinux.ru> 2.5.6-alt1
- 2.5.4 -> 2.5.6

* Mon Apr 29 2024 Anton Farygin <rider@altlinux.ru> 2.5.4-alt1
- 2.4.35 -> 2.5.4

* Tue Apr 09 2024 Anton Farygin <rider@altlinux.ru> 2.4.35-alt1
- 2.4.33 -> 2.4.35

* Tue Mar 05 2024 Anton Farygin <rider@altlinux.ru> 2.4.33-alt1
- 2.4.30 -> 2.4.33

* Tue Feb 13 2024 Anton Farygin <rider@altlinux.ru> 2.4.30-alt1
- 2.4.21 -> 2.4.30

* Sat Jan 27 2024 Anton Farygin <rider@altlinux.ru> 2.4.21-alt1
- 2.4.2 -> 2.4.21

* Tue Oct 24 2023 Anton Farygin <rider@altlinux.ru> 2.4.2-alt1
- 2.3.2 -> 2.4.2

* Sun Jul 23 2023 Anton Farygin <rider@altlinux.ru> 2.3.2-alt1
- 2.2.7 -> 2.3.2

* Fri May 26 2023 Anton Farygin <rider@altlinux.ru> 2.2.7-alt1
- 2.2.5  -> 2.2.7

* Wed May 03 2023 Anton Farygin <rider@altlinux.ru> 2.2.5-alt1
- 2.1.3 -> 2.2.5

* Fri Dec 30 2022 Anton Farygin <rider@altlinux.ru> 2.1.3-alt1
- 2.1.2 -> 2.1.3

* Tue Nov 01 2022 Anton Farygin <rider@altlinux.ru> 2.1.2-alt1
- 1.6.1 -> 2.1.2

* Tue Aug 30 2022 Anton Farygin <rider@altlinux.ru> 1.6.1-alt1
- 1.4.5 -> 1.6.1

* Thu Jun 23 2022 Anton Farygin <rider@altlinux.ru> 1.4.5-alt1
- 1.4.0 -> 1.4.5

* Fri May 27 2022 Anton Farygin <rider@altlinux.ru> 1.4.0-alt1
- 1.3.2 -> 1.4.0

* Wed Apr 20 2022 Anton Farygin <rider@altlinux.ru> 1.3.2-alt1
- 1.3.1 -> 1.3.2

* Sun Feb 20 2022 Anton Farygin <rider@altlinux.ru> 1.3.1-alt1
- 1.3.0 -> 1.3.1

* Sat Feb 12 2022 Anton Farygin <rider@altlinux.ru> 1.3.0-alt1
- 1.2.2 -> 1.3.0

* Mon Nov 29 2021 Anton Farygin <rider@altlinux.ru> 1.2.2-alt1
- 1.2.2

* Mon Nov 01 2021 Anton Farygin <rider@altlinux.ru> 1.2.1-alt1
- 1.2.1

* Fri Oct 29 2021 Anton Farygin <rider@altlinux.ru> 1.2.0-alt1
- 1.2.0

* Tue Oct 12 2021 Anton Farygin <rider@altlinux.ru> 1.1.0-alt1
- first build for ALT
