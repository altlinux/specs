Name:		seabattle
Version:	1.0.0
Release:	alt1
Summary:	seabattle
Group:		Games/Boards
License:	GPLv3+
URL:		https://bitbucket.org/admsasha/seabattle
Source0:	%{name}-%{version}.tar.gz

BuildRequires(pre): rpm-macros-cmake
BuildRequires:	cmake 
BuildRequires:	gcc-c++
BuildRequires:	libSDL3-devel libSDL3_ttf-devel libSDL3_image-devel libSDL3_mixer-devel

%description
A classic sea battle game implemented in C++ using SDL3 libraries.
Place your ships on a grid, take turns firing at the enemy's field, 
and try to sink all enemy vessels before they sink yours.

%prep
%setup -q

%build
cd desktop
%cmake
%cmake_build

%install
cd desktop
%cmake_install


%files
%doc README.md
%{_bindir}/%{name}
%{_datadir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/pixmaps/%{name}.png

%changelog
* Tue Dec 29 2026 Alexander Danilov <admsasha@altlinux.org> 1.0.0-alt1
- First build.
