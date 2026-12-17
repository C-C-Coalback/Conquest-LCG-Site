async def call_the_storm(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if chosen_planet != self.action_object.misc_target_planet:
        if self.action_object.chosen_first_card:
            if primary_player.check_for_trait_at_planet(chosen_planet, "Space Wolves"):
                og_pla, og_pos = self.action_object.misc_target_unit
                secondary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
                secondary_player.move_unit_to_planet(og_pla, og_pos, chosen_planet)
                self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "No Space Wolves unit present ath that planet.")
