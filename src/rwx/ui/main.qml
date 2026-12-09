import QtQuick
import QtQuick.Layouts
import QtQuick.Controls

import Rwx.Components

ApplicationWindow {
    id: window
    width: 800
    height: 450
    visible: true
    // title: (model.info.name || "untitled") + " | " + model.info.mimeType + " | rwx"
    title: `${window.controller.info.name} | rwx`

    required property var controller
    required property var info
    required property url qml

    Loader {
        id: viewerLoader
        anchors.fill: parent
    }

    footer: StatusBar {
        info: window.info
        statusLeft: viewerLoader.item.statusLeft ?? null
        statusRight: viewerLoader.item.statusRight ?? null
    }

    Component.onCompleted: viewerLoader.setSource(window.qml, { controller: window.controller })
}
