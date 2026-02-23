/* GraphQL Mutations */

export const CREATE_EVENT = `
  mutation CreateEvent($input: CreateEventInput!) {
    createEvent(input: $input) {
      id
      title
      startTime
      endTime
      status
      movability
      type
      slotType
      priority
      location
      participants
      createdBy
    }
  }
`

export const UPDATE_EVENT = `
  mutation UpdateEvent($id: String!, $changes: UpdateEventInput!) {
    updateEvent(id: $id, changes: $changes) {
      id
      title
      startTime
      endTime
      status
      movability
      type
      notes
    }
  }
`

export const DELETE_EVENT = `
  mutation DeleteEvent($id: String!, $reason: String!) {
    deleteEvent(id: $id, reason: $reason) {
      success
      message
    }
  }
`

export const CONFIRM_TENTATIVE = `
  mutation ConfirmTentative($id: String!) {
    confirmTentative(id: $id) {
      id
      title
      status
    }
  }
`

export const MARK_NOTIFICATION_READ = `
  mutation MarkNotificationRead($id: String!) {
    markNotificationRead(id: $id) {
      success
      message
    }
  }
`

export const MARK_ALL_NOTIFICATIONS_READ = `
  mutation MarkAllNotificationsRead {
    markAllNotificationsRead {
      success
      message
    }
  }
`
