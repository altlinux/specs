Name: libe_sqlite3
Version: 1.0.0
Release: alt1

Summary: SQLitePCLRaw native e_sqlite3 shim using system SQLite

License: MIT
Group: System/Libraries
Url: https://github.com/ericsink/SQLitePCL.raw
# Original shim sources maintained in this gear repository.
Source: %name-%version.tar

BuildRequires: gcc libsqlite3-devel >= 3.55.0-alt1

%description
Native e_sqlite3 ABI shim for .NET SQLitePCLRaw, forwarding SQLite calls to
system libsqlite3 without bundling an engine. Encryption is unsupported.

%package -n libe_sqlite3_0
Summary: SQLitePCLRaw native e_sqlite3 ABI library
Group: System/Libraries
# The snapshot API first appears in this ALT SQLite build.
Requires: libsqlite3 >= 3.55.0-alt1

%description -n libe_sqlite3_0
Native e_sqlite3 loader entry point for .NET SQLitePCLRaw v2 and v3.
All database operations, including WAL snapshots, use system SQLite.
The key and rekey APIs return SQLITE_ERROR; encryption is unsupported.

%prep
%setup

%build
%make_build CFLAGS="%optflags"

%install
%makeinstall_std LIBDIR=%_libdir

%files -n libe_sqlite3_0
%doc LICENSE README.md provider-symbols.json
%_libdir/libe_sqlite3.so.0
# Runtime loader name used by SQLitePCLRaw DllImport("e_sqlite3").
%_libdir/libe_sqlite3.so

%changelog
* Sun Dec 13 2026 Vitaly Lipatov <lav@altlinux.ru> 1.0.0-alt1
- initial build of the system SQLite shim for SQLitePCLRaw.

