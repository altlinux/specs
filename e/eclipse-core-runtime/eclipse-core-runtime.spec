%define _unpackaged_files_terminate_build 1

Name: eclipse-core-runtime
Version: 4.41
Release: alt1

Summary: Eclipse platform runtime libraries
License: EPL-2.0
Group: Development/Java
URL: https://eclipse.dev/eclipse/
VCS: https://github.com/eclipse-platform/eclipse.platform.git
BuildArch: noarch

Source0: %name-%version.tar
Source1: reactor.pom
Source2: contenttype.pom
Source3: runtime.pom
Source4: expressions.pom
Source5: filesystem.pom
Source6: variables.pom
Source7: ant-core.pom
Source8: resources.pom

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.apache.ant:ant)
BuildRequires: mvn(org.apache.ant:ant-launcher)
BuildRequires: mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires: mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires: mvn(org.eclipse.platform:org.eclipse.osgi)
BuildRequires: mvn(org.eclipse.platform:org.eclipse.equinox.common)
BuildRequires: mvn(org.eclipse.platform:org.eclipse.equinox.registry)
BuildRequires: mvn(org.eclipse.platform:org.eclipse.equinox.preferences)
BuildRequires: mvn(org.eclipse.platform:org.eclipse.equinox.app)
BuildRequires: mvn(org.eclipse.platform:org.eclipse.core.jobs)
BuildRequires: mvn(org.osgi:org.osgi.service.prefs)
BuildRequires: mvn(org.osgi:org.osgi.service.log)
BuildRequires: mvn(org.osgi:org.osgi.service.component.annotations)
BuildRequires: mvn(org.osgi:org.osgi.namespace.extender)
BuildRequires: mvn(org.osgi:org.osgi.util.function)
BuildRequires: mvn(org.osgi:org.osgi.util.promise)
BuildRequires: mvn(org.osgi:osgi.annotation)
BuildRequires: mvn(net.java.dev.jna:jna)
BuildRequires: mvn(net.java.dev.jna:jna-platform)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)
BuildRequires: mvn(org.assertj:assertj-core)

%description
The Eclipse Core runtime integrates the OSGi framework, registry, jobs,
and preferences. This source also builds the filesystem, workspace and
other libraries shared by headless Eclipse tools.

%package -n eclipse-core-contenttype
Summary: Eclipse content type service
Group: Development/Java

%description -n eclipse-core-contenttype
Content type definitions, detection, and extension points.

%package -n eclipse-core-expressions
Summary: Eclipse core expression engine
Group: Development/Java

%description -n eclipse-core-expressions
Evaluates property expressions used by Eclipse extensions.

%package -n eclipse-core-filesystem
Summary: Eclipse file system abstractions
Group: Development/Java

%description -n eclipse-core-filesystem
File store abstractions for the Eclipse workspace.

%package -n eclipse-core-variables
Summary: Eclipse configurable variable substitution
Group: Development/Java

%description -n eclipse-core-variables
Variable expansion for Eclipse tools and launch configurations.

%package -n eclipse-ant-core
Summary: Ant integration for Eclipse
Group: Development/Java

%description -n eclipse-ant-core
Headless Ant integration used by the Eclipse workspace.

%package -n eclipse-core-resources
Summary: Eclipse workspace resource model
Group: Development/Java

%description -n eclipse-core-resources
Workspace projects, files, builders and resource change notifications.

%prep
%setup
mkdir -p .alt-reactor/.mvn
cp %SOURCE1 .alt-reactor/pom.xml
mkdir -p .alt-reactor/{contenttype,runtime,expressions,filesystem}
mkdir -p .alt-reactor/{variables,ant-core,resources}
cp %SOURCE2 .alt-reactor/contenttype/pom.xml
cp %SOURCE3 .alt-reactor/runtime/pom.xml
cp %SOURCE4 .alt-reactor/expressions/pom.xml
cp %SOURCE5 .alt-reactor/filesystem/pom.xml
cp %SOURCE6 .alt-reactor/variables/pom.xml
cp %SOURCE7 .alt-reactor/ant-core/pom.xml
cp %SOURCE8 .alt-reactor/resources/pom.xml
find runtime resources debug ant -path '*/META-INF/MANIFEST.MF' \
    -exec sed -i 's/\.qualifier$//' {} +

%build
cd .alt-reactor
export JAVA21_HOME=%_jvmdir/java-21-openjdk
%mvn_package :eclipse-core-runtime-reactor __noinstall
%mvn_build -s -j

%install
cd .alt-reactor
%mvn_install

%files -f .alt-reactor/.mfiles-org.eclipse.core.runtime
%doc LICENSE NOTICE

%files -n eclipse-core-contenttype -f .alt-reactor/.mfiles-org.eclipse.core.contenttype

%files -n eclipse-core-expressions -f .alt-reactor/.mfiles-org.eclipse.core.expressions

%files -n eclipse-core-filesystem -f .alt-reactor/.mfiles-org.eclipse.core.filesystem

%files -n eclipse-core-variables -f .alt-reactor/.mfiles-org.eclipse.core.variables

%files -n eclipse-core-resources -f .alt-reactor/.mfiles-org.eclipse.core.resources

%files -n eclipse-ant-core -f .alt-reactor/.mfiles-org.eclipse.ant.core

%changelog
* Wed Nov 25 2026 Ivan Khanas <xeno@altlinux.org> 4.41-alt1
- Initial build for ALT.
