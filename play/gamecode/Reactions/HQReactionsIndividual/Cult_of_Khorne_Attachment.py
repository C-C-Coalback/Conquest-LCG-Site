from ... import CardClasses

async def cult_of_khorne_attachment(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    card = CardClasses.AttachmentCard(
        "Cult of Khorne", "Attach to an army unit. Attached unit gets +2 ATK.",
        "Wargear.", 1, "Chaos", "Loyal", 0, False, type_of_units_allowed_for_attachment="Army", extra_attack=2
    )
    not_own_attachment = False
    if player_owning_card.get_number() != primary_player.get_number():
        not_own_attachment = True
    if player_owning_card.attach_card(card, planet_pos, unit_pos, not_own_attachment=not_own_attachment,
                                      relic_check_allowed=False):
        _, og_pla, og_pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
        del primary_player.headquarters[og_pos]
        primary_player.adjust_own_reactions(og_pla, og_pos)
        self.delete_reaction()
