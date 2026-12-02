%global import_path pkgcmp

Name:    pkgcmp
Version: 0.3.1
Release: alt1

Summary: A utility for comparing lists of RPM packages
Summary(ru_RU.UTF-8): Утилита для сравнения списков RPM пакетов
License: MIT
Group:   Development/Tools
URL:     https://gitlab.basealt.space/semenovai/pkgcmp
VCS:     https://gitlab.basealt.space/semenovai/pkgcmp

Source0: %name-%version.tar
Patch0: %name-%version-%release.patch

BuildRequires(pre): rpm-macros-golang /proc
BuildRequires: rpm-build-golang

%description
A utility for comparing lists of RPM packages.
Shows differences in package composition and their versions.
Supports output of additional information about packages from the database.

%description -l ru_RU.UTF-8
Утилита командной строки для сравнения двух списков RPM пакетов.
Показывает различия в составе пакетов и их версиях.
Поддерживает вывод дополнительной информации о пакетах из базы данных.

%package -n golang-%name-devel
Summary: Golang module for %name
Summary(ru_RU.UTF-8): Golang-модуль для pkgcmp
Group:   Development/Tools
AutoReq: no
BuildArch: noarch

%description -n golang-%name-devel
Golang module for pkgcmp.

%description -n golang-%name-devel -l ru_RU.UTF-8
Golang-модуль для pkgcmp.

%prep
%setup -q
%autopatch -p1

%build
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%{import_path}"

%golang_prepare

export GOPATH="$BUILDDIR:%go_path"
%golang_build cmd/pkgcmp

%install
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%{import_path}"
export GOPATH="%go_path"
%golang_install
mkdir -p %buildroot%_datadir/%name
install -pm644 report.html %buildroot%_datadir/%name/
install -pm644 base.db %buildroot%_datadir/%name/
# create directories for man pages
mkdir -p %buildroot%_mandir/man1
mkdir -p %buildroot%_mandir/ru/man1
# copy the compressed man pages
install -pm644 pkgcmp.1.xz %buildroot%_mandir/man1/
install -pm644 ru.pkgcmp.1.xz %buildroot%_mandir/ru/man1/pkgcmp.1.xz

%files
%doc README* LICENSE
%_bindir/pkgcmp
%dir %_datadir/%name/
%_datadir/%name/report.html
%_datadir/%name/base.db
%_mandir/man1/pkgcmp.1.xz
%_mandir/ru/man1/pkgcmp.1.xz

%files -n golang-%name-devel
%go_path/src/%import_path

%changelog
* Wed Dec 02 2026 Leontiy Volodin <lvol@altlinux.org> 0.3.1-alt1
- New version 0.3.1.
- Upstream:
  + new Golang version pkgcmp.
  + restore lost files.

* Tue Oct 14 2025 Leontiy Volodin <lvol@altlinux.org> 0.2.1.0.1.6352-alt1
- New version 0.2.1-1-g6352f5eb.
- Upstream:
  + update repo.csv.

* Mon Mar 31 2025 Leontiy Volodin <lvol@altlinux.org> 0.2.1-alt1.1
- Fixed url tag.
- Added vcs tag.

* Wed Mar 19 2025 Leontiy Volodin <lvol@altlinux.org> 0.2.1-alt1
- Initial build for ALT Sisyphus (by Andrey Semenow aka trefas@).

