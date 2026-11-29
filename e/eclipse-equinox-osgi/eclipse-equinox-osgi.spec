%define _unpackaged_files_terminate_build 1

Name: eclipse-equinox-osgi
Version: 4.41
Release: alt1

Epoch: 1
Summary: Eclipse OSGi framework
License: EPL-2.0 AND Apache-2.0
Group: Development/Java
URL: https://eclipse.dev/equinox/
VCS: https://github.com/eclipse-equinox/equinox.git
BuildArch: noarch

Source0: %name-%version.tar
Source1: osgi.pom
Source2: prepare-osgi.py
Source3: common.pom
Source4: state.pom
Source5: reactor.pom

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires: mvn(org.eclipse.pde:org.eclipse.pde.api.tools.annotations)
BuildRequires: mvn(org.osgi:osgi.annotation)
BuildRequires: mvn(org.osgi:org.osgi.service.component.annotations)
BuildRequires: mvn(org.osgi:org.osgi.namespace.extender)
BuildRequires: mvn(org.osgi:org.osgi.util.function)
BuildRequires: mvn(org.osgi:org.osgi.util.promise)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: mvn(org.mockito:mockito-core)

%description
Equinox is the OSGi framework implementation used by the Eclipse platform.

%package -n eclipse-equinox-common
Summary: Common Eclipse runtime utilities
Group: Development/Java

%description -n eclipse-equinox-common
Common runtime interfaces and utilities shared by Eclipse Platform bundles.

%package -n eclipse-equinox-osgi-compatibility-state
Summary: Equinox state and resolver compatibility fragment
Group: Development/Java

%description -n eclipse-equinox-osgi-compatibility-state
Equinox resolver and state implementation for applications that use the
legacy resolver APIs.

%prep
%setup
export PATH=%_jvmdir/java-21-openjdk/bin:$PATH
python3 %SOURCE2 %SOURCE1
mkdir -p .alt-common .alt-state .alt-reactor/.mvn
cp %SOURCE3 .alt-common/pom.xml
cp %SOURCE4 .alt-state/pom.xml
cp %SOURCE5 .alt-reactor/pom.xml
sed -i 's/\.qualifier$//' \
    bundles/org.eclipse.equinox.common/META-INF/MANIFEST.MF \
    bundles/org.eclipse.osgi.compatibility.state/META-INF/MANIFEST.MF

%build
cd .alt-reactor
%mvn_package :equinox-framework-reactor __noinstall
%mvn_build -s -j

%install
cd .alt-reactor
%mvn_install

install -d %buildroot%_javadir/eclipse
ln -s ../%name/org.eclipse.osgi.jar %buildroot%_javadir/eclipse/osgi.jar

%files -f .alt-reactor/.mfiles-org.eclipse.osgi
%dir %_javadir/eclipse
%_javadir/eclipse/osgi.jar
%doc LICENSE NOTICE bundles/org.eclipse.osgi/about.html

%files -n eclipse-equinox-common -f .alt-reactor/.mfiles-org.eclipse.equinox.common

%files -n eclipse-equinox-osgi-compatibility-state -f .alt-reactor/.mfiles-org.eclipse.osgi.compatibility.state

%changelog
* Wed Nov 25 2026 Ivan Khanas <xeno@altlinux.org> 1:4.41-alt1
- New version.
- Build the Equinox OSGi framework from source.

* Thu Dec 15 2016 Igor Vlasenko <viy@altlinux.ru> 1:4.6.0-alt0.1jpp
- bootstrap pack of jars created with jppbootstrap script
- temporary package to satisfy circular dependencies

* Thu Feb 11 2016 Igor Vlasenko <viy@altlinux.ru> 1:4.5.1-alt0.2jpp
- added osgi provides

* Fri Jan 22 2016 Igor Vlasenko <viy@altlinux.ru> 1:4.5.1-alt0.1jpp
- bootstrap pack of jars created with jppbootstrap script
- temporary package to satisfy circular dependencies

