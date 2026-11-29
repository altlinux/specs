%define _unpackaged_files_terminate_build 1

Name: eclipse-text
Version: 4.41
Release: alt1

Summary: Eclipse text models and edits
License: EPL-2.0
Group: Development/Java
URL: https://eclipse.dev/eclipse/
VCS: https://github.com/eclipse-platform/eclipse.platform.ui.git
BuildArch: noarch

Source0: %name-%version.tar
Source1: reactor.pom
Source2: commands.pom
Source3: text.pom

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.eclipse.platform:org.eclipse.core.runtime)
BuildRequires: mvn(org.eclipse.platform:org.eclipse.equinox.common)
BuildRequires: mvn(org.eclipse.platform:org.eclipse.equinox.preferences)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)
BuildRequires: mvn(org.junit.platform:junit-platform-suite)

%description
Document models, edits, and text projection used by Eclipse tools.
The library works without the Eclipse desktop UI.

%package -n eclipse-core-commands
Summary: Eclipse command framework
Group: Development/Java

%description -n eclipse-core-commands
Core command definitions and dispatch for Eclipse applications.

%prep
%setup
mkdir -p .alt-reactor/{.mvn,commands,text}
cp %SOURCE1 .alt-reactor/pom.xml
cp %SOURCE2 .alt-reactor/commands/pom.xml
cp %SOURCE3 .alt-reactor/text/pom.xml
sed -i 's/\.qualifier$//' \
    bundles/org.eclipse.core.commands/META-INF/MANIFEST.MF \
    bundles/org.eclipse.text/META-INF/MANIFEST.MF

%build
cd .alt-reactor
export JAVA21_HOME=%_jvmdir/java-21-openjdk
%mvn_package :eclipse-text-reactor __noinstall
%mvn_build -s -j

%install
cd .alt-reactor
%mvn_install

%files -f .alt-reactor/.mfiles-org.eclipse.text
%doc LICENSE NOTICE

%files -n eclipse-core-commands -f .alt-reactor/.mfiles-org.eclipse.core.commands

%changelog
* Wed Nov 25 2026 Ivan Khanas <xeno@altlinux.org> 4.41-alt1
- Initial build for ALT.
