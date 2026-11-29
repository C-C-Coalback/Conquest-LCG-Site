async def terminator_armour(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if primary_player.check_for_trait_at_planet(chosen_planet, "Scout"):
        og_pla, og_pos = self.action_object.misc_target_unit
        if og_pla != chosen_planet:
            primary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
            primary_player.move_unit_to_planet(og_pla, og_pos, chosen_planet)
            self.action_cleanup()
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "No Scout unit present at that planet.")
