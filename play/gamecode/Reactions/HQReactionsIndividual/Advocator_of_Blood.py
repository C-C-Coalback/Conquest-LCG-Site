async def advocator_of_blood(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if (player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army" and
        player_owning_card.check_if_faction_given_pos(planet_pos, unit_pos, "Chaos")) or \
            player_owning_card.check_for_trait_given_pos(planet_pos, unit_pos, "Khorne"):
        player_owning_card.remove_damage_from_pos(planet_pos, unit_pos, 1)
        _, og_pla, og_pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
        damage = primary_player.get_damage_given_pos(og_pla, og_pos)
        primary_player.set_damage_given_pos(og_pla, og_pos, damage + 1)
        reaction.misc_counter += 1
        if reaction.misc_counter > 1:
            self.delete_reaction()
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target", current_reaction + " can only target Chaos army units and Khorne units.")
