import React, { useEffect, useState } from "react";
import { useForm } from "react-hook-form";
import { toast } from "sonner";
import api from "@/api"; // Axios instance with token
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from "@/components/ui/dialog";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";

const AddItemModal = ({ open, onOpenChange }) => {
  const [categories, setCategories] = useState([]);
  const [units, setUnits] = useState([]);

  const {
    register,
    handleSubmit,
    reset,
    setValue,
    formState: { errors },
  } = useForm();

  // Fetch categories and units from backend
  useEffect(() => {
    const fetchData = async () => {
      try {
        const [catRes, unitRes] = await Promise.all([
          api.get("categories/"),
          api.get("units/"),
        ]);
        setCategories(catRes.data);
        setUnits(unitRes.data);
      } catch (error) {
        console.error("Failed to fetch categories or units", error);
        toast.error("Failed to load categories or units");
      }
    };

    if (open) fetchData(); // fetch when modal opens
  }, [open]);

  const onSubmit = async (data) => {
    try {
      await api.post("items/", data); // POST to backend
      toast.success(`${data.name} has been added to inventory`);
      reset();
      onOpenChange(false);
    } catch (error) {
      console.error(error);
      if (error.response?.status === 401) {
        toast.error("Unauthorized! Please login again.");
      } else {
        toast.error("Failed to add item. Please try again.");
      }
    }
  };

  const handleCancel = () => {
    reset();
    onOpenChange(false);
  };

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader>
          <DialogTitle>Add New Inventory Item</DialogTitle>
          <DialogDescription>
            Enter the details for the new inventory item.
          </DialogDescription>
        </DialogHeader>

        <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
          {/* Name & Category */}
          <div className="grid grid-cols-2 gap-4">
            <div>
              <Label htmlFor="name">Item Name</Label>
              <Input
                id="name"
                {...register("name", { required: true })}
                placeholder="e.g., Rice"
              />
              {errors.name && (
                <span className="text-sm text-destructive">
                  Item name is required
                </span>
              )}
            </div>

            <div>
              <Label htmlFor="category">Category</Label>
              <Select onValueChange={(value) => setValue("category", value)}>
                <SelectTrigger>
                  <SelectValue placeholder="Select category" />
                </SelectTrigger>
                <SelectContent>
                  {categories.map((cat) => (
                    <SelectItem key={cat.id || cat} value={cat.name || cat}>
                      {cat.name || cat}
                    </SelectItem>
                  ))}
                </SelectContent>
              </Select>
            </div>
          </div>

          {/* Current Stock & Min Threshold */}
          <div className="grid grid-cols-2 gap-4">
            <div>
              <Label htmlFor="currentStock">Current Stock</Label>
              <Input
                id="currentStock"
                type="number"
                {...register("currentStock", { required: true, min: 0 })}
                placeholder="0"
              />
              {errors.currentStock && (
                <span className="text-sm text-destructive">
                  Stock is required
                </span>
              )}
            </div>

            <div>
              <Label htmlFor="minThreshold">Min Threshold</Label>
              <Input
                id="minThreshold"
                type="number"
                {...register("minThreshold", { required: true, min: 0 })}
                placeholder="0"
              />
              {errors.minThreshold && (
                <span className="text-sm text-destructive">
                  Threshold is required
                </span>
              )}
            </div>
          </div>

          {/* Unit & Supplier */}
          <div className="grid grid-cols-2 gap-4">
            <div>
              <Label htmlFor="unit">Unit</Label>
              <Select onValueChange={(value) => setValue("unit", value)}>
                <SelectTrigger>
                  <SelectValue placeholder="Select unit" />
                </SelectTrigger>
                <SelectContent>
                  {units.map((unit) => (
                    <SelectItem key={unit.id || unit} value={unit.name || unit}>
                      {unit.name || unit}
                    </SelectItem>
                  ))}
                </SelectContent>
              </Select>
            </div>

            <div>
              <Label htmlFor="supplier">Supplier</Label>
              <Input
                id="supplier"
                {...register("supplier", { required: true })}
                placeholder="e.g., Global Foods"
              />
              {errors.supplier && (
                <span className="text-sm text-destructive">
                  Supplier is required
                </span>
              )}
            </div>
          </div>

          <DialogFooter>
            <Button type="button" variant="outline" onClick={handleCancel}>
              Cancel
            </Button>
            <Button type="submit">Add Item</Button>
          </DialogFooter>
        </form>
      </DialogContent>
    </Dialog>
  );
};

export default AddItemModal;
