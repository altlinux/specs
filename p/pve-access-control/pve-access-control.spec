%def_enable check

%define _unpackaged_files_terminate_build 1
%add_findreq_skiplist %perl_vendor_privlib/PVE/API2/TFA.pm
%filter_from_requires /^perl.PVE.Cluster.pm./d
%filter_from_requires /^perl.PVE.DataCenterConfig.pm./d

Name: pve-access-control
Summary: PVE access control library
Version: 9.2.4
Release: alt1
License: AGPL-3.0+
Group: Development/Perl
Url: https://www.proxmox.com
Vcs: git://git.proxmox.com/git/pve-apiclient.git
Source: %name-%version.tar

ExclusiveArch: x86_64 aarch64 loongarch64

Provides: perl-%name = %EVR
# from debian/control
Provides: libpve-access-control = %EVR

Requires: perl(HTTP/Status.pm)
Requires: pve-common >= 9.2.10
Requires: libpve-cluster-perl >= 9.1.11

BuildRequires: pve-doc-generator
BuildRequires: pve-common >= 9.2.10
BuildRequires: perl(MIME/Base32.pm) perl(MIME/Base64.pm) perl(Digest/SHA.pm)
BuildRequires: perl(Encode.pm)
BuildRequires: perl(Crypt/OpenSSL/Random.pm) perl(Crypt/OpenSSL/RSA.pm)
BuildRequires: perl(Net/SSLeay.pm) perl(Net/IP.pm)
BuildRequires: perl(HTTP/Status.pm)
BuildRequires: perl(JSON.pm)
BuildRequires: perl(URI.pm)
BuildRequires: perl(UUID.pm)
BuildRequires: perl(Authen/PAM.pm)

BuildRequires: perl(PVE/Cluster.pm)
BuildRequires: perl(PVE/DataCenterConfig.pm)
BuildRequires: perl(PVE/CLIFormatter.pm)
BuildRequires: perl(PVE/CLIHandler.pm)
BuildRequires: perl(PVE/JSONSchema.pm)
BuildRequires: perl(PVE/PTY.pm)
BuildRequires: perl(PVE/RESTHandler.pm)
BuildRequires: perl(PVE/Tools.pm)
BuildRequires: perl(PVE/OTP.pm)
BuildRequires: perl(PVE/Ticket.pm)
BuildRequires: perl(PVE/Cluster.pm)
BuildRequires: perl(PVE/INotify.pm)
BuildRequires: perl(PVE/ProcFSTools.pm)
BuildRequires: perl(PVE/RESTEnvironment.pm)
BuildRequires: perl(PVE/SafeSyslog.pm)

BuildRequires: perl(PVE/RS/TFA.pm)
BuildRequires: perl(PVE/RS/OpenId.pm)

%if_enabled check
BuildRequires: perl(Test/More.pm)
BuildRequires: perl(Test/MockModule.pm)
BuildRequires: perl(TAP/Harness.pm)
%endif

# TODO: Store first names, last names and comments as plain UTF-8 in user.cfg.
# Keep escaping field separators, percent signs and control characters, and
# continue accepting existing percent-encoded values. Change only the
# access-control writer, leaving the shared encode_text helper unchanged.

%description
This package contains the role based user management and access
control function used by Proxmox VE.

%prep
%setup

%install
%makeinstall_std -C src

%check
%if_enabled check
%make -C src/test check
%endif

%files
%doc debian/copyright
%_bindir/oathkeygen
%_sbindir/pveum
%_man1dir/pveum.1*
%perl_vendor_privlib/PVE/*
%_datadir/bash-completion/completions/pveum
%_datadir/zsh/vendor-completions/_pveum

%changelog
* Tue Dec 15 2026 Sergey Konev <darisishe@altlinux.org> 9.2.4-alt1
- 9.2.4.
- Preserve UTF-8 ticket handling, token normalization and audit logging on ALT.

* Thu Nov 05 2026 Alexey Shabalin <shaba@altlinux.org> 9.2.0-alt1
- 9.2.0
- Fixed UTF-8 user configuration, nested ACLs and API token identifiers.
- Fixed authentication with UTF-8 and legacy browser cookies.
- Accepted all Russian letters in group names.
- Recorded the actual actor and logged ACL changes after saving them.
- Correctly identified API token deletion in audit messages.
- Enabled regression tests during package builds.

* Wed Jul 22 2026 Sergey Konev <darisishe@altlinux.org> 9.1.1-alt2
- Normalize token expire and privsep return types (Closes: 57303)

* Wed Jun 10 2026 Sergey Konev <darisishe@altlinux.org> 9.1.1-alt1
-  9.1.1

* Fri May 08 2026 Sergey Konev <darisishe@altlinux.org> 9.0.5-alt3
- Fix groupname regex: restore underscore, drop whitespace

* Thu Apr 09 2026 Sergey Konev <darisishe@altlinux.org> 9.0.5-alt2
- Add support UTF-8 in ADDC to groupname

* Tue Jan 20 2026 Sergey Konev <darisishe@altlinux.org> 9.0.5-alt1
- 9.0.5

* Wed Aug 13 2025 Sergey Konev <darisishe@altlinux.org> 9.0.3-alt1
- 9.0.3

* Fri Jul 11 2025 Ivan A. Melnikov <iv@altlinux.org> 8.2.0-alt3
- NMU: build on loongarch64

* Tue Mar 18 2025 Sergey Konev <darisishe@altlinux.org> 8.2.0-alt2
- fix UTF8 username in user.cfg (thx kustovdv@)

* Thu Nov 28 2024 Alexey Shabalin <shaba@altlinux.org> 8.2.0-alt1
- 8.2.0

* Thu Aug 29 2024 Andrew A. Vasilyev <andy@altlinux.org> 8.1.4-alt1
- 8.1.4
- ALT: fix for UTF-8 encoding of LDAP data

* Fri Mar 29 2024 Andrew A. Vasilyev <andy@altlinux.org> 8.1.3-alt1
- 8.1.3

* Wed Mar 13 2024 Andrew A. Vasilyev <andy@altlinux.org> 8.1.2-alt1
- 8.1.2

* Wed Feb 28 2024 Andrew A. Vasilyev <andy@altlinux.org> 8.1.1-alt1
- 8.1.1

* Fri Dec 01 2023 Andrew A. Vasilyev <andy@altlinux.org> 7.4.3-alt3
- temporarily revert 'use TFA authentication api v2' commit (Closes: #48619)

* Mon Oct 30 2023 Andrew A. Vasilyev <andy@altlinux.org> 7.4.3-alt2
- add logging for user status and ACL changes

* Thu May 25 2023 Andrew A. Vasilyev <andy@altlinux.org> 7.4.3-alt1
- 7.4-3
- add copyright file

* Fri Mar 24 2023 Andrew A. Vasilyev <andy@altlinux.org> 7.4.2-alt1
- 7.4-2

* Sat Mar 11 2023 Andrew A. Vasilyev <andy@altlinux.org> 7.3.2-alt1
- 7.3-2

* Tue Nov 29 2022 Andrew A. Vasilyev <andy@altlinux.org> 7.2.5-alt1
- 7.2-5

* Mon Oct 03 2022 Alexey Shabalin <shaba@altlinux.org> 7.2.4-alt1
- 7.2-4

* Thu May 05 2022 Andrew A. Vasilyev <andy@altlinux.org> 7.1.8-alt1
- 7.1-8

* Sun Mar 06 2022 Alexey Shabalin <shaba@altlinux.org> 7.1.6-alt1
- 7.1-6
- build as separate package

