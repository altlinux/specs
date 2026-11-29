Name: smallrye-common-annotation
Version: 2.17.1
Release: alt1

Summary: Annotations shared by SmallRye libraries
License: Apache-2.0
Group: Development/Java
URL: https://github.com/smallrye/smallrye-common
VCS: https://github.com/smallrye/smallrye-common.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: 0001-Build-SmallRye-annotations-with-the-system-CDI-API-a.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(io.smallrye:jandex-maven-plugin)
BuildRequires: mvn(jakarta.enterprise:jakarta.enterprise.cdi-api:4.1.0)

%description
Annotations shared by SmallRye libraries for thread use, API stability and
dependency injection.

%prep
%setup
%autopatch -p1

%build
cd annotation
%mvn_build -j

%install
cd annotation
%mvn_install

%files -f annotation/.mfiles
%doc LICENSE

%changelog
* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 2.17.1-alt1
- Initial build for ALT.
