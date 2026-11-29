Name: reactor-bom
Version: 2025.0.8
Release: alt1

Summary: Maven bill of materials for Project Reactor
License: Apache-2.0
Group: Development/Java
URL: https://projectreactor.io/
VCS: https://github.com/reactor/reactor
Source: %name-%version.tar
Patch: alt-offline-bom-publication.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: java-21-openjdk-devel
BuildRequires: xgradle

%description
The Reactor BOM aligns dependency versions across the Project Reactor
release train.

%prep
%setup -q
%autopatch -p1

%build
%gradle_publish

%install
%mvn_package :reactor-bom %name
%gradle_register_bom --artifacts=reactor-bom
%gradle_install

%files -f .mfiles-%name
%doc LICENSE README.md

%changelog
* Mon Nov 23 2026 Ivan Khanas <xeno@altlinux.org> 2025.0.8-alt1
- Initial build for ALT.
