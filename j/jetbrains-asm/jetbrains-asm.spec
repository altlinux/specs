%define _unpackaged_files_terminate_build 1

Name: jetbrains-asm
Version: 9.10.1
Release: alt1

Summary: IntelliJ Platform fork of ASM bytecode library
License: BSD-3-Clause
Group: Development/Java
Url: https://github.com/JetBrains/intellij-deps-asm
VCS: https://github.com/JetBrains/intellij-deps-asm.git
BuildArch: noarch

Source0: %name-%version.tar
Patch0: %name-%version-alt.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: shadow-gradle-plugin
BuildRequires: checkstyle
BuildRequires: jacoco
BuildRequires: mvn(org.codehaus.janino:janino)

%description
A JetBrains fork of the ASM bytecode library with an IntelliJ-specific
aggregate artifact that relocates ASM classes to the
org.jetbrains.org.objectweb.asm namespace.

%package -n jetbrains-asm-bom
Summary: BOM for JetBrains ASM modules
Group: Development/Java

%description -n jetbrains-asm-bom
Maven BOM that aligns the versions of JetBrains ASM modules.

%package -n jetbrains-asm-core
Summary: JetBrains ASM core module
Group: Development/Java

%description -n jetbrains-asm-core
Core API for reading, writing and analyzing Java bytecode.

%package -n jetbrains-asm-analysis
Summary: JetBrains ASM analysis module
Group: Development/Java

%description -n jetbrains-asm-analysis
Control-flow and data-flow analysis API for Java bytecode.

%package -n jetbrains-asm-commons
Summary: JetBrains ASM commons module
Group: Development/Java

%description -n jetbrains-asm-commons
Common class adapters and utilities built on the ASM API.

%package -n jetbrains-asm-test
Summary: JetBrains ASM test utilities
Group: Development/Java

%description -n jetbrains-asm-test
Test support utilities published by the JetBrains ASM project.

%package -n jetbrains-asm-tree
Summary: JetBrains ASM tree module
Group: Development/Java

%description -n jetbrains-asm-tree
Tree representation and API for Java bytecode.

%package -n jetbrains-asm-util
Summary: JetBrains ASM utility module
Group: Development/Java

%description -n jetbrains-asm-util
Utilities for inspecting and verifying Java bytecode.

%prep
%setup -q
%autopatch -p1

%mvn_compat_version org.ow2.asm:* %version
%mvn_package org.jetbrains.intellij.deps:asm-all jetbrains-asm
%mvn_package org.ow2.asm:asm-bom jetbrains-asm-bom
%mvn_package org.ow2.asm:asm jetbrains-asm-core
%mvn_package org.ow2.asm:asm-analysis jetbrains-asm-analysis
%mvn_package org.ow2.asm:asm-commons jetbrains-asm-commons
%mvn_package org.ow2.asm:asm-test jetbrains-asm-test
%mvn_package org.ow2.asm:asm-tree jetbrains-asm-tree
%mvn_package org.ow2.asm:asm-util jetbrains-asm-util

%build
# Build the production modules used by the upstream aggregate artifact.
%gradle_build -Prelease :asm:jar :asm-analysis:jar :asm-commons:jar \
    :asm-tree:jar :asm-util:jar
# The upstream publication adds the aggregate asm-all artifact.
%gradle_publish -Pintellij.asm -Prelease

%install
%gradle_register \
    --artifacts=asm-all,asm,asm-analysis,asm-commons,asm-test,asm-tree,asm-util
%gradle_register_bom --artifacts=asm-bom
%gradle_install

%check
%gradle_check

%files -f .mfiles-jetbrains-asm
%doc --no-dereference LICENSE.txt

%files -n jetbrains-asm-bom -f .mfiles-jetbrains-asm-bom
%files -n jetbrains-asm-core -f .mfiles-jetbrains-asm-core
%files -n jetbrains-asm-analysis -f .mfiles-jetbrains-asm-analysis
%files -n jetbrains-asm-commons -f .mfiles-jetbrains-asm-commons
%files -n jetbrains-asm-test -f .mfiles-jetbrains-asm-test
%files -n jetbrains-asm-tree -f .mfiles-jetbrains-asm-tree
%files -n jetbrains-asm-util -f .mfiles-jetbrains-asm-util

%changelog
* Sat Nov 14 2026 Ivan Khanas <xeno@altlinux.org> 9.10.1-alt1
- Initial build for ALT.
