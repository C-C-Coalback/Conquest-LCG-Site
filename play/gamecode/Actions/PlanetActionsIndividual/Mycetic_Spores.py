async def mycetic_spores(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.action_object.chosen_first_card:
        if primary_player.search_card_at_planet(chosen_planet, "Termagant", ability_checking=False):
            origin_planet, origin_pos = self.action_object.misc_target_unit
            dest_planet = chosen_planet
            primary_player.reset_aiming_reticle_in_play(origin_planet, origin_pos)
            primary_player.move_unit_to_planet(origin_planet, origin_pos, dest_planet)
            self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "No Termagant tokens present at that planet.")
