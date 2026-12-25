# NOTE: will package once the first release is available

%global app_name NextBroom

Name:           nextbroom
Version:        ?
Release:        1%{?dist}
Summary:        Cross-Platform Level Editor

License:        GPL-3.0-only
URL:            https://codeberg.org/NextBroomTeam/NextBroom
Source0:        https://codeberg.org/NextBroomTeam/NextBroom/archive/v%{version}/%{name}-%{version}.tar.gz

ExclusiveArch:  x86_64 aarch64

BuildRequires:  gcc-c++ >= 13
BuildRequires:  cmake >= 3.25
BuildRequires:  ninja-build
BuildRequires:  git
BuildRequires:  pandoc
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtsvg-devel
BuildRequires:  assimp-devel
BuildRequires:  catch2-devel
BuildRequires:  fmt-devel
BuildRequires:  freetype-devel
BuildRequires:  freeimage-devel
BuildRequires:  tinyxml2-devel
BuildRequires:  miniz-devel
BuildRequires:  glew-devel
BuildRequires:  mesa-libGL-devel
BuildRequires:  mesa-libGLU-devel
BuildRequires:  libXi-devel
BuildRequires:  libXrandr-devel
BuildRequires:  libXxf86vm-devel
BuildRequires:  desktop-file-utils

Requires:       hicolor-icon-theme
Requires:       qt6-qtbase

%description
NextBroom is a modern cross-platform level editor for Quake-engine based
games. It supports full editing in 3D and up to three 2D views, with
unlimited undo/redo, robust vertex editing, entity editing with FGD and DEF
file support, and much more.

Supported games include Quake, Quake 2, Quake 3 (partial), Hexen 2,
Daikatana, and more.

%prep
%setup -q -n NextBroom-%{version}

%build
%cmake -GNinja \
  -DCMAKE_BUILD_TYPE=Release \
  -DTB_ENABLE_CCACHE=ON \
  -DTB_ENABLE_PCH=OFF
# export QT_QPA_PLATFORM=offscreen
%cmake_build

%install
%cmake_install

desktop-file-install --dir=%{buildroot}%{_datadir}/applications \
  --set-key=Exec --set-value="env QT_QPA_PLATFORM=xcb nextbroom %F" \
  app/resources/linux/nextbroom.desktop

for icon in app/resources/linux/icons/icon_*.png; do
  size="${icon##*/icon_}"
  size="${size%.png}"
  install -Dpm 0644 "$icon" \
    "%{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/nextbroom.png"
done

%files
%license LICENSE.txt
%{_bindir}/nextbroom
%{_datadir}/applications/nextbroom.desktop
%{_datadir}/icons/hicolor/*/apps/nextbroom.png
%{_datadir}/mime/packages/nextbroom.xml
%{_datadir}/NextBroom/
