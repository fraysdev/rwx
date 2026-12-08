import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Rectangle {
    id: root

    required property var controller

    readonly property real maxZoom: 32.0
    readonly property real minZoom: 0.05
    property real zoom: 1.0

    property real accumulation: 0
    property real limit: 120


    color: "transparent"

    Flickable {
        id: imageFlickable
        anchors.fill: parent
        boundsBehavior: Flickable.OvershootBounds
        clip: true

        contentHeight: Math.max(image.height, height)
        contentWidth: Math.max(image.width, width)

        AnimatedImage {
            id: image
            source: root.controller.source
            asynchronous: true
            smooth: true

            width: implicitWidth * root.zoom
            height: implicitHeight * root.zoom
            x: (imageFlickable.contentWidth - width) / 2
            y: (imageFlickable.contentHeight - height) / 2
        }
    }

    MouseArea {
        anchors.fill: parent
        acceptedButtons: Qt.NoButton
        cursorShape: imageFlickable.dragging ? Qt.ClosedHandCursor : Qt.OpenHandCursor

        onWheel: (event) => {
            // Reversing touchpad scroll if natural scrolling enabled
            root.accumulation += event.inverted ? -event.angleDelta.y : event.angleDelta.y;

            const rotation = Math.trunc(root.accumulation / root.limit);
            if (rotation != 0) {
                root.accumulation -= root.limit * rotation;
                root.zoomAtCenter(root.zoom * Math.pow(1.15, rotation))
            }
        }
    }

    function zoomAtCenter(newZoom) {
        newZoom = Math.max(minZoom, Math.min(maxZoom, newZoom))
        if (newZoom === root.zoom)
            return

        const px = imageFlickable.width / 2
        const py = imageFlickable.height / 2
        const ix = (imageFlickable.contentX + px - image.x) / root.zoom
        const iy = (imageFlickable.contentY + py - image.y) / root.zoom

        root.zoom = newZoom
        imageFlickable.contentX = image.x + ix * root.zoom - px
        imageFlickable.contentY = image.y + iy * root.zoom - py
        imageFlickable.returnToBounds()
    }
}
