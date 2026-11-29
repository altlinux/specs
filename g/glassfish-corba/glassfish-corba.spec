%define _unpackaged_files_terminate_build 1

Name: glassfish-corba
Version: 5.0.3
Release: alt1

Summary: GlassFish CORBA ORB, APIs and compiler tools
License: EPL-2.0
Group: Development/Java
Url: https://github.com/eclipse-ee4j/orb
Vcs: https://github.com/eclipse-ee4j/orb.git

Source: %name-%version.tar
Patch: %name-system.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires: mvn(org.apache.ant:ant-junit)
BuildRequires: mvn(jakarta.transaction:jakarta.transaction-api)
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires: mvn(org.jacoco:jacoco-maven-plugin)
BuildRequires: mvn(org.glassfish.pfl:pfl-basic)
BuildRequires: mvn(org.glassfish.pfl:pfl-dynamic)
BuildRequires: mvn(org.glassfish.pfl:pfl-tf)
BuildRequires: mvn(org.glassfish.gmbal:gmbal-api-only)
BuildRequires: mvn(org.glassfish.gmbal:gmbal)
BuildRequires: mvn(org.glassfish.external:management-api)
BuildRequires: mvn(org.ow2.asm:asm)
BuildRequires: mvn(org.ow2.asm:asm-util)
BuildRequires: mvn(org.osgi:osgi.core)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(commons-io:commons-io)

%description
GlassFish CORBA provides the ORB, OMG and Java RMI APIs, CSI v2 IDL
bindings, internal APIs, exception annotation processor, IDL compiler
and RMI compiler tools used by Eclipse ORB and GlassFish.

%package javadoc
Summary: Javadoc for %name
Group: Development/Java

%description javadoc
API documentation for the GlassFish CORBA libraries and compiler tools.

%prep
%setup
%patch -p1

%mvn_file org.glassfish.corba:idlj %name/idlj
%mvn_file org.glassfish.corba:rmic %name/rmic
%mvn_file org.glassfish.corba:glassfish-corba-omgapi %name/glassfish-corba-omgapi
%mvn_file org.glassfish.corba:glassfish-corba-csiv2-idl %name/glassfish-corba-csiv2-idl
%mvn_file org.glassfish.corba:exception-annotation-processor %name/exception-annotation-processor
%mvn_file org.glassfish.corba:glassfish-corba-orb %name/glassfish-corba-orb
%mvn_file org.glassfish.corba:glassfish-corba-internal-api %name/glassfish-corba-internal-api

%build
%mvn_build -- -Dmaven.compiler.release=11

%install
%mvn_install
%jpackage_script com.sun.tools.corba.ee.idl.toJavaPortable.Compile "" "" %name/idlj %name-idlj
%jpackage_script org.glassfish.rmic.Main "" "" %name:glassfish-pfl:glassfish-gmbal:glassfish-management-api:asm:asm-util:asm-commons %name-rmic

%files -f .mfiles
%doc LICENSE.md NOTICE.md README.md
%_bindir/%name-idlj
%_bindir/%name-rmic

%files javadoc -f .mfiles-javadoc
%doc LICENSE.md NOTICE.md

%changelog
* Mon Nov 16 2026 Ivan Khanas <xeno@altlinux.org> 5.0.3-alt1
- Initial build for Sisyphus.
