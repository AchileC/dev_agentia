/* GraphQL Queries */

export const GET_EVENTS = `
  query GetEvents($fromDate: String!, $toDate: String!) {
    events(fromDate: $fromDate, toDate: $toDate) {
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
      participantsList
      createdBy
      createdAt
      updatedAt
      notes
    }
  }
`

export const GET_ALL_EVENTS = `
  query GetAllEvents {
    allEvents {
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
      participantsList
      createdBy
      createdAt
      updatedAt
      notes
    }
  }
`

export const GET_EVENT = `
  query GetEvent($id: String!) {
    event(id: $id) {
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
      participantsList
      createdBy
      createdAt
      updatedAt
      notes
    }
  }
`

export const CHECK_CONFLICTS = `
  query CheckConflicts($startTime: String!, $endTime: String!, $excludeEventId: String) {
    checkConflicts(startTime: $startTime, endTime: $endTime, excludeEventId: $excludeEventId) {
      conflictLevel
      conflictsWith
      message
    }
  }
`

export const GET_PENDING_TENTATIVES = `
  query GetPendingTentatives {
    pendingTentatives {
      id
      title
      startTime
      endTime
      status
      movability
      type
      location
      participants
      participantsList
      createdBy
      createdAt
      notes
    }
  }
`

export const GET_NOTIFICATIONS = `
  query GetNotifications($unreadOnly: Boolean!) {
    notifications(unreadOnly: $unreadOnly) {
      id
      eventId
      action
      performedBy
      message
      read
      createdAt
    }
  }
`
