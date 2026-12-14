Name:          attoparser
Version:       2.0.10
Release:       alt1

Summary:       Java parser for XML and HTML markup
License:       Apache-2.0
Group:         Development/Java
URL:           https://www.attoparser.org
VCS:           https://github.com/attoparser/attoparser
BuildArch:     noarch

Source0:       %name-%version.tar

BuildRequires(pre): rpm-macros-java
BuildRequires: rpm-build-java
BuildRequires: maven-local
BuildRequires: jpackage-default

BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)

%description
Attoparser is a SAX-style event-based parser - though
it does not implement the SAX standard - but it can
also act as a DOM-style parser.

%javadoc_package

%prep
%setup

%build
%mvn_build

%install
%mvn_install

%files -f .mfiles

%changelog
* Fri Dec 11 2026 Anton Meleshnikov <alton@altlinux.org> 2.0.10-alt1
- New version.
- Cleanup spec.
- Add javadoc.

* Mon Jun 08 2026 Ilfat Aminov <aminov@altlinux.org> 2.0.7-alt1
- First build for ALT.
