import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Rectangle {
    id: root

    required property var controller

    color: "transparent"

    Image {
        id: image
        anchors.fill: parent
        source: root.controller.source
        asynchronous: true
        fillMode: Image.PreserveAspectFit
    }

    Text {
        anchors.centerIn: parent
        visible: image.status === Image.Error
        text: "Cannot load image"
    }
}
