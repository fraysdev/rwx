import QtQuick
import QtQuick.Layouts
import QtQuick.Controls

import "components"

ApplicationWindow {
    id: window
    width: 800
    height: 450
    visible: true
    // title: (model.info.name || "untitled") + " | " + model.info.mimeType + " | rwx"
    title: `${window.controller.info.name} (${window.controller.encoding} ${window.controller.lineBreak}) | rwx`

    required property url qml
    required property var controller

    Loader {
        id: viewerLoader
        anchors.fill: parent
    }

    footer: StatusBar {
        controller: window.controller
    }

    Component.onCompleted: viewerLoader.setSource(window.qml, { controller: window.controller })
}
