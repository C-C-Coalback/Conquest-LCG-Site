async def run_down(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if secondary_player.get_card_type_given_pos(-2, unit_pos) == "Army":
        if not secondary_player.check_for_trait_given_pos(-2, unit_pos, "Elite"):
            if not secondary_player.get_immune_to_enemy_events(-2, unit_pos):
                dest = self.reactions_needing_resolving[0].get_planet_pos()
                secondary_player.move_unit_to_planet(-2, unit_pos, dest)
                self.delete_reaction()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Targeted unit is immune to enemy events.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              current_reaction + " cannot target Elite units.")
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target", current_reaction + " can only target army units.")
