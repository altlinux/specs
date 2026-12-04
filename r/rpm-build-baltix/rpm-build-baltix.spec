Name:          rpm-build-baltix
Version:       0.2.3
Release:       alt1
Summary:       Build helper for Baltix scheme-based RPM packages
License:       MIT
Group:         Development/Ruby
BuildArch:     noarch
Url:           https://altlinux.space/majioa/baltix
Vcs:           https://altlinux.space/majioa/baltix.git
Packager:      Baltix Development Team <baltix@packages.altlinux.org>

Source:        %name-%version.tar
Requires:      rpm-macros-baltix = %EVR
Requires:      gem-baltix
Requires:      rake

%description
Build helper for RPM packages using the Baltix scheme.


%package       -n rpm-macros-baltix
Summary:       RPM macros for building with Baltix
Group:         Development/Ruby
BuildArch:     noarch
Requires:      ruby >= 3.0.0

%description   -n rpm-macros-baltix
RPM build actions and Ruby layout macros for Baltix.


%package       -n rpm-build-baltix-pypi
Summary:       RPM build integration for Baltix PyPI packages
Group:         Development/Python3
Requires:      rpm-build-baltix = %EVR
Requires:      python3

%description   -n rpm-build-baltix-pypi
Python file layout for building PyPI packages with Baltix.


%package       -n rpm-build-baltix-rocks
Summary:       RPM build integration for Baltix LuaRocks packages
Group:         Development/Other
Requires:      rpm-build-baltix = %EVR
Requires:      rpm-build-rocks >= 5.5.1-alt1
Requires:      rocks(luarocks) >= 3.13.0
Requires:      liblua5.5-devel
Requires:      zip
Requires:      unzip

%description   -n rpm-build-baltix-rocks
Build tools and RPM integration for packaging Lua 5.5 rocks with Baltix.


%prep
%setup

%install
install -Dpm 0644 macros.baltix %buildroot%_rpmlibdir/macros.d/baltix
install -Dpm 0644 macros.baltix.pypi %buildroot%_rpmlibdir/macros.d/baltix.pypi
install -Dpm 0644 macros.baltix.rocks %buildroot%_rpmlibdir/macros.d/baltix.rocks
install -Dpm 0644 baltix.env %buildroot%_rpmlibdir/macros.d/baltix.env
install -Dpm 0755 baltix.req %buildroot%_rpmlibdir/baltix.req
install -Dpm 0755 baltix.req.files %buildroot%_rpmlibdir/baltix.req.files
install -Dpm 0755 baltix.prov %buildroot%_rpmlibdir/baltix.prov
install -Dpm 0755 baltix.prov.files %buildroot%_rpmlibdir/baltix.prov.files


%files
%doc LICENSE
%_rpmlibdir/macros.d/baltix.env
%_rpmlibdir/baltix.req
%_rpmlibdir/baltix.req.files
%_rpmlibdir/baltix.prov
%_rpmlibdir/baltix.prov.files


%files         -n rpm-macros-baltix
%doc LICENSE
%_rpmlibdir/macros.d/baltix


%files         -n rpm-build-baltix-pypi
%doc LICENSE
%_rpmlibdir/macros.d/baltix.pypi


%files         -n rpm-build-baltix-rocks
%doc LICENSE
%_rpmlibdir/macros.d/baltix.rocks


%changelog
* Thu Dec 03 2026 Pavel Skrylev <majioa@altlinux.org> 0.2.3-alt1
- + package the fallback Python layout as rpm-build-baltix-pypi
- + package the fallback LuaRocks layout and build tools as
    rpm-build-baltix-rocks

* Mon Nov 30 2026 Pavel Skrylev <majioa@altlinux.org> 0.2.2-alt1
- ^ 0.2.1 -> 0.2.2
- + exposed the target Ruby layout for native RPM builds
- - removed the redundant dependency helper and its state files
- * clarified the helper package summary and description
- * required gem-baltix for RPM build actions
- * required the rake command for RPM build recipes
- * read dependency files prepared by Baltix during the build
- ! fixed executable dependency lookup for native and Baltix-driven RPMs in
    the merged /usr layout
- ! restored the Ruby command directory used by migrated specs
- ! restored system-library defaults for native extension builds

* Mon Nov 23 2026 Pavel Skrylev <majioa@altlinux.org> 0.2.1-alt1
- ^ 0.2 -> 0.2.1
- > defaulted dependency generation to manual mode
- + added post-build dependency generation mode
- * clarified the helper package summary and description
- * read dependency files prepared by Baltix during the build
- * packaged the 0.2.1 macros and dependency helper
- - removed the redundant dependency helper and its state files

* Sun Nov 22 2026 Pavel Skrylev <majioa@altlinux.org> 0.2-alt1
- + Added dependency generation on demand through Baltix predeps.
- * Updated RPM action macros and adopted the standard Ruby layout.
- * Retained the macros needed to rebuild gem-baltix 0.2-alt1.

* Thu Nov 19 2026 Pavel Skrylev <majioa@altlinux.org> 0.1-alt1
- + built rpm-build-baltix 0.1 for Sisyphus.
- + packaged the RPM build macros and dependency generators
