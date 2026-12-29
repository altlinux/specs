Name: psqlodbc
Version: 18.00.0011
Release: alt1

Summary: The official PostgreSQL ODBC Driver
License: LGPLv2+
Group: Databases

Url: http://odbc.postgresql.org
Source: %name-%version.tar

BuildRequires: libunixODBC-devel
BuildRequires: libpq-devel

%description
The official PostgreSQL ODBC Driver

%package -n lib%name
Group: Databases
Summary: The official PostgreSQL ODBC Driver
Provides: %name

%description -n lib%name
The official PostgreSQL ODBC Driver

%prep
%setup

%build
%autoreconf
%configure
%make_build

%install
%makeinstall_std

%files -n lib%name
%_libdir/%{name}*
%doc docs/*

%changelog
* Tue Dec 29 2026 Alexei Takaseev <taf@altlinux.org> 18.00.0011-alt1
- 18.00.0011

* Mon Dec 28 2026 Alexei Takaseev <taf@altlinux.org> 18.00.0010-alt1
- 18.00.0010 (Fixes: CVE-2026-159032, CVE-2026-159033, CVE-2026-159034, CVE-2026-159035,
                     CVE-2026-159036, CVE-2026-159037, CVE-2026-159038, CVE-2026-159039)

* Thu Dec 10 2026 Alexei Takaseev <taf@altlinux.org> 18.00.0009-alt1
- 18.00.0009 (Fixes: CVE-2026-149018, CVE-2026-149019, CVE-2026-149020)

* Mon Nov 30 2026 Alexei Takaseev <taf@altlinux.org> 18.00.0008-alt1
- 18.00.0008 (Fixes: CVE-2026-138404, CVE-2026-138405, CVE-2026-138406)

* Thu Nov 26 2026 Alexei Takaseev <taf@altlinux.org> 18.00.0007-alt1
- 18.00.0007 (Fixes: CVE-2026-136499, CVE-2026-136500, CVE-2026-136501, CVE-2026-136502,
                     CVE-2026-136503, CVE-2026-136504, CVE-2026-136505, CVE-2026-136506,
                     CVE-2026-136507, CVE-2026-136508, CVE-2026-136509, CVE-2026-136510,
                     CVE-2026-136511, CVE-2026-136512, CVE-2026-136513, CVE-2026-136514,
                     CVE-2026-136515)

* Tue Nov 03 2026 Alexei Takaseev <taf@altlinux.org> 18.00.0006-alt1
- 18.00.0006 (Fixes: CVE-2026-120057, CVE-2026-120058, CVE-2026-120059, CVE-2026-120060,
                     CVE-2026-120061, CVE-2026-120062, CVE-2026-120063, CVE-2026-120064,
                     CVE-2026-120065, CVE-2026-120066, CVE-2026-120067)

* Tue Oct 13 2026 Alexei Takaseev <taf@altlinux.org> 18.00.0005-alt1
- 18.00.0005

* Tue Sep 15 2026 Alexei Takaseev <taf@altlinux.org> 18.00.0004-alt1
- 18.00.0004

* Fri Sep 11 2026 Alexei Takaseev <taf@altlinux.org> 18.00.0003-alt1
- 18.00.0003

* Thu Jul 09 2026 Alexei Takaseev <taf@altlinux.org> 18.00.0002-alt1
- 18.00.0000
- Change Source: and URL:
- Change BR: postgresql-devel -> libpq-devel to reduce the build environment

* Sun Sep 17 2023 Alexei Takaseev <taf@altlinux.org> 16.00.0000-alt1
- 16.00.0000

* Thu Aug 24 2023 Michael Shigorin <mike@altlinux.org> 15.00.0000-alt1
- 15.00.0000 (closes: #47251)
- clarified License:

* Tue Jul 10 2018 Michael Shigorin <mike@altlinux.org> 10.03.0000-alt1
- initial release (based on mageia package)

