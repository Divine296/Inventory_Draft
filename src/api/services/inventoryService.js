// src/api/services/inventoryService.js
import api from "@/api"; // your axios instance

class InventoryService {
  // Fetch all inventory items with optional query parameters
  async getInventoryItems(params = {}, token) {
    const response = await api.get("/items/", {
      params,
      headers: { Authorization: `Bearer ${token}` },
    });
    return response.data;
  }

  // Get a single inventory item by ID
  async getInventoryItemById(itemId, token) {
    const response = await api.get(`/items/${itemId}/`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    return response.data;
  }

  // Create a new inventory item
  async createInventoryItem(itemData, token) {
    const response = await api.post("/items/", itemData, {
      headers: { Authorization: `Bearer ${token}` },
    });
    return response.data;
  }

  // Update an inventory item
  async updateInventoryItem(itemId, updates, token) {
    const response = await api.put(`/items/${itemId}/`, updates, {
      headers: { Authorization: `Bearer ${token}` },
    });
    return response.data;
  }

  // Delete an inventory item
  async deleteInventoryItem(itemId, token) {
    const response = await api.delete(`/items/${itemId}/`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    return response.data;
  }

  // Update stock for an item (add, subtract, or set)
  async updateStock(itemId, quantity, operation = "set", token) {
    const response = await api.patch(
      `/items/${itemId}/stock/`,
      { quantity, operation },
      { headers: { Authorization: `Bearer ${token}` } }
    );
    return response.data;
  }

  // Fetch low stock items (threshold optional)
  async getLowStockItems(threshold = 0, token) {
    const response = await api.get(`/items/low-stock/`, {
      params: { threshold },
      headers: { Authorization: `Bearer ${token}` },
    });
    return response.data;
  }

  // Fetch inventory activities (audit log)
  async getInventoryActivities(params = {}, token) {
    const response = await api.get(`/items/activities/`, {
      params,
      headers: { Authorization: `Bearer ${token}` },
    });
    return response.data;
  }
}

export const inventoryService = new InventoryService();
export default inventoryService;
