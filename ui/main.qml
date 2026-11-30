import QtQuick
import QtQuick.Layouts
import QtQuick.Controls

import "components"
import "viewers"

ApplicationWindow {
    id: window
    width: 800
    height: 450
    visible: true
    // title: (model.info.name || "untitled") + " | " + model.info.mimeType + " | rwx"
    title: `${model.fileName} (${model.encoding} ${model.lineBreak}) | rwx`

    required property var model

    TextViewer {
        anchors.fill: parent
        text: window.model.content
    }

    footer: StatusBar {
        model: window.model
    }
}
